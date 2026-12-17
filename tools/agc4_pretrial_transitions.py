"""Frozen AGC4 pretrial: screened 5-min transitions, recorded-input replay, not causal."""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from dataclasses import replace
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean, median

from greenhouse_digital_twin.physics.universal_microclimate import _abs_hum
from tools.agc4_pretrial_trend import grid
from tools.agc4_pretrial_validation import D0, STEP, observed, simulator, vector
from tools.agc_measured_forcing_replay import measured_forcing, rollout

DEVICE_FIELDS = {
    "vent": ("vent_lee", "vent_wind"),
    "led": ("led",),
    "pipe": ("pipe_low",),
    "screen": ("en_scr", "blk_scr"),
}
CONTROL_SPAN = {"vent": .08, "led": 0., "pipe": 2.0, "screen": .05}
ACTION_STEP = {"vent": .18, "led": 1., "pipe": 5.0, "screen": .30}
ONSET_STEP = {"vent": .07, "led": 1., "pipe": 1.0, "screen": .15}
VARIABLES = ("T_C", "RH_pp", "AH_g_m3")
DIRECTION_BAND = (.30, 2., .35)
HORIZONS = (5, 15, 30, 60)
PRE = 6
SHORT = 6
LONG = 12


def span(values):
    return max(values) - min(values)


def value(row, fields):
    return [getattr(row, f) for f in fields]


def columns(rows, fields):
    return list(zip(*(value(r, fields) for r in rows)))


def signed_steps(base, row, fields):
    return [v-b for v,b in zip(value(row,fields), base)]


def direction(x, band):
    return (x >= band) - (x <= -band)


def select(rows):
    """Choose monotone-ish, sustained steps without reading indoor target values."""
    events = []
    rejected = Counter()
    for i in range(PRE, len(rows)-SHORT+1):
        r = rows[i]
        old = rows[i-1]
        pre = rows[i-PRE:i]
        for key, fields in DEVICE_FIELDS.items():
            if key == "led" and any(x.led not in (0, 1) for x in (r, old)):
                continue
            candidates = sorted(
                ((abs(d), j, 1 if d>0 else -1) for j,d in
                 enumerate(signed_steps(value(old,fields), r, fields))), reverse=True)
            if candidates[0][0] < ONSET_STEP[key]-1e-9:
                continue
            rejected[key, "onset_edges"] += 1
            _, dominant, sense = candidates[0]
            base = [median(x) for x in columns(pre,fields)]
            if any(span(x) > CONTROL_SPAN[key]+1e-9 for x in columns(pre,fields)):
                rejected[key, "unstable_before"] += 1
                continue

            def qualify(n):
                post = rows[i:i+n]
                allrows = pre + post
                if len(post) != n or any(x.imputed for x in allrows):
                    return "missing"
                if any(x.density != old.density for x in allrows):
                    return "density_change"
                if key == "led" and any(x.led not in (0, 1) for x in allrows):
                    return "nonbinary_led"
                tracks = [
                    signed_steps(base, x, fields) for x in post
                ]
                vals = [sense*y[dominant] for y in tracks]
                # Require a 30 min response-oriented ramp or step held in the final
                # 15 minutes; pipe is a water-temperature proxy and may slew.
                if min(vals[:3]) < -1e-9 or min(vals[3:]) < ACTION_STEP[key]-1e-9:
                    return "not_held"
                if any(sense*d < -CONTROL_SPAN[key]-1e-9
                       for y in tracks for j,d in enumerate(y) if j != dominant):
                    return "opposed_channel"
                for other, names in DEVICE_FIELDS.items():
                    if other!=key and any(span(col) > CONTROL_SPAN[other]+1e-9
                                          for col in columns(allrows,names)):
                        return "other_device_changed"
                if (span([x.t_out for x in allrows]) > 1.5 or
                    span([_abs_hum(x.t_out, x.rh_out) for x in allrows]) > 1.2 or
                    span([x.rad for x in allrows]) > 100 or
                    span([x.wind for x in allrows]) > 2.5 or
                    span([x.heat_em for x in allrows]) > 35 or
                    any(x.rain>.5 for x in allrows)):
                    return "weather_changed"
                # At lamp steps, separate natural sun rather than aligning against
                # a simultaneous dawn/dusk ramp.
                if key == "led" and max(x.rad for x in allrows) > 10:
                    return "led_not_dark"
                return None

            failure = qualify(SHORT)
            if failure:
                rejected[key, failure] += 1
                continue
            longer = qualify(LONG)
            duration = LONG if longer is None else SHORT
            events.append(dict(index=i, device=key, sense=sense, longest=duration,
                               dominant=fields[dominant],
                               longer_failure=longer, action_before=dict(zip(fields,base))))
    # De-duplicate overlapping ramps of the same device in chronological order.
    kept = []
    blocked_until = {}
    for x in events:
        i, key = x["index"], x["device"]
        if i <= blocked_until.get(key, -1):
            rejected[key,"overlap"] += 1
            continue
        kept.append(x)
        blocked_until[key] = i + x["longest"] - 1
    return kept, {
        device: {reason:n for (d, reason), n in sorted(rejected.items()) if d==device}
        for device in DEVICE_FIELDS
    }


def episode(times, rows, e, snap):
    i = e["index"]
    n = e["longest"]
    origin = rows[i-1]
    future = rows[i:i+n]
    inputs = list(measured_forcing(origin, future))
    if any(r.par_in is not None or r.co2_air is not None or not r.imputed or
           r.t_air != origin.t_air or r.rh_air != origin.rh_air for r in inputs):
        raise RuntimeError("Unexpected future indoor value in replay drivers")
    fixed = [replace(r, **e["action_before"]) for r in inputs]
    age = (times[i]-D0)//STEP
    actual = [observed(origin)] + [observed(r) for r in future]
    replay = [observed(origin)] + [vector(*t) for t in rollout(simulator,inputs,origin,age,snap)]
    held = [observed(origin)] + [vector(*t) for t in rollout(simulator,fixed,origin,age,snap)]
    ws = rows[i-PRE:i+n]
    a0 = observed(origin)
    out_ah = _abs_hum(origin.t_out, origin.rh_out)
    day = "dark" if max(r.rad for r in ws)<10.0001 else (
        "day" if min(r.rad for r in ws)>=50 else "mixed")
    key = e['device']
    move = {"vent":("open","close"),"led":("on","off"),
            "pipe":("rise","fall"), "screen":("close","open")}[key][e["sense"]<0]
    return {
        **{k:v for k,v in e.items() if k not in ("index","sense","longest")},
        "change":move, "action_time":times[i].isoformat(),
        "origin":times[i-1].isoformat(), "darkness":day,
        "duration_min":n*5, "pre_indoor": [observed(x) for x in rows[i-PRE:i]],
        "origin_inside_minus_outside_T_C":origin.t_air-origin.t_out,
        "origin_inside_minus_outside_AH_g_m3":a0[2]-out_ah,
        "weather_ranges":{f:[min(getattr(x,f) for x in ws),max(getattr(x,f) for x in ws)]
                          for f in ("t_out","wind","rad","heat_em")},
        "actuators":{d:{k:[getattr(r,k) for r in ws] for k in f} for d,f in DEVICE_FIELDS.items()},
        "actual":actual,"replay":replay,"hold_only_this_action":held,
    }


def threshold_arrival(e, method, j, sign):
    """Sustained half final change; only if independent 60 min check + plateau."""
    if e["duration_min"] < 60:
        return None
    band = DIRECTION_BAND[j]
    pre = [a[j] for a in e["pre_indoor"]]
    if span(pre) > band:
        return None
    vals = [a[j]-e[method][0][j] for a in e[method]]
    end = vals[-4:]
    delta = mean(end)
    # Plateau must stay within a stated bandwidth or a quarter of the change.
    if direction(delta, band) != sign or not sign or span(end) > max(band,.25*abs(delta)):
        return None
    tolerance = .10*abs(delta)
    # Timing not assigned for earlier opposite excursion or crossed-then-reversed
    # episodes. Start is trace index zero (5 min before first changed logged action).
    if min(sign*d for d in vals) < -max(.5*band,tolerance):
        return None
    for j in range(1, len(vals)-2):
        if min(sign*d for d in vals[j:j+3]) >= .5*abs(delta):
            if all(sign*d >= .5*abs(delta)-tolerance for d in vals[j:]):
                return j*5
    return None


def score(group):
    out = {}
    for mins in HORIZONS:
        rows = [e for e in group if e["duration_min"] >= mins]
        if not rows:
            continue
        d = {"n":len(rows),"n_days":len({e["action_time"][:10] for e in rows})}
        i = mins//5
        for j,var in enumerate(VARIABLES):
            band = DIRECTION_BAND[j]
            obs = [e["actual"][i][j]-e["actual"][0][j] for e in rows]
            sim = [e["replay"][i][j]-e["replay"][0][j] for e in rows]
            fix = [e["hold_only_this_action"][i][j]-e["hold_only_this_action"][0][j] for e in rows]
            sgn = [(direction(a,band),direction(b,band)) for a,b in zip(obs,sim)]
            nlarge = sum(a!=0 for a,_ in sgn)
            values = {
                "obs_mean_delta":mean(obs),"obs_median_delta":median(obs),
                "replay_mean_delta":mean(sim),"replay_median_delta":median(sim),
                "hold_only_action_median_delta":median(fix),
                "replay_minus_hold_action_median":median([p-q for p,q in zip(sim,fix)]),
                "replay_delta_rmse":math.sqrt(mean((p-a)**2 for p,a in zip(sim,obs))),
                "persistence_delta_rmse":math.sqrt(mean(a*a for a in obs)),
                "hold_action_delta_rmse":math.sqrt(mean((p-a)**2 for p,a in zip(fix,obs))),
                "marked_n":nlarge, "marked_sign_hit":sum(a!=0 and a==b for a,b in sgn),
                "marked_sign_wrong":sum(a!=0 and a*b<0 for a,b in sgn),
                "marked_pred_flat":sum(a!=0 and b==0 for a,b in sgn),
                "obs_flat_pred_marked":sum(a==0 and b!=0 for a,b in sgn),
            }
            if mins == 60:
                pairs = []
                for e in rows:
                    s = direction(mean(a[j] for a in e["actual"][-4:])-e["actual"][0][j],band)
                    a = threshold_arrival(e,"actual",j,s)
                    p = threshold_arrival(e,"replay",j,s)
                    if a is not None or p is not None:
                        pairs.append([e["action_time"],a,p])
                values["qualified_60min_half_response"] = {
                    "observed_n":sum(a is not None for _,a,_ in pairs),
                    "replay_n":sum(p is not None for _,_,p in pairs),
                    "pairs":[[ts,a,p] for ts,a,p in pairs if a is not None and p is not None],
                    "not_a_device_time_constant":True,
                }
            d[var] = values
        out[mins]=d
    return out


def summarize(episodes):
    result = {}
    for d in DEVICE_FIELDS:
        per = [e for e in episodes if e["device"]==d]
        # Different action polarities cannot share a signed average.
        group = {"all":per}
        for flag in sorted({e["change"] for e in per}):
            group[flag] = [e for e in per if e["change"]==flag]
        result[d] = {key:score(ee) for key,ee in group.items()}
    return result


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--climate",required=True,type=Path)
    a.add_argument("--output",type=Path,required=True)
    args = a.parse_args()
    times, rows = grid(args.climate)
    # Warm-up first full day kept for state estimation, not event scoring.
    all_events, rejected = select(rows)
    choices = [e for e in all_events if e["index"]>=288]
    snaps = {}
    if choices:
        origins = {e["index"]-1 for e in choices}
        def capture(i,plant,mass,adj):
            if i in origins:
                snaps[i] = deepcopy(plant), mass, adj
        simulator().run(rows[:max(origins)+1], on_state=capture,
                        age_steps=(times[0]-D0)//STEP)
    episodes = [episode(times,rows,e,snaps[e["index"]-1]) for e in choices]
    result = {
        "climate_file":args.climate.name, "sha256":sha256(args.climate.read_bytes()).hexdigest(),
        "official_pretrial_source":"https://doi.org/10.4121/e1ee9de9-6ce9-4502-a37c-34b5b1372bed.v1",
        "sheet":"weather_climate","indoor_channels":["t_air","rh"],
        "grid_start":times[0].isoformat(),"grid_end":times[-1].isoformat(),
        "grid_slots":len(rows),"imputed_slots":sum(r.imputed for r in rows),
        "notes":[
            "Original frozen AGC4 dwarf-tomato parameters; no fitting or edits. This is one Dutch compartment (2023), distinct from evaluated Kassim steady scenarios.",
            "The final pre-action row anchors T/RH/CO2, and history up to that row supplies crop/thermal store. Future indoor targets are masked and used only for scoring; future recorded outdoor forcing and action records deliberately revealed, so not forecasting.",
            "Window positions, recorded thermal rail water temperature (not pump state or heat power), LED binary feedback (not measured watts nor per-treatment PAR), screen position; CO2 supply/fog flow absent. These are screened observational changes; feedback control, residual weather, radiation/CO2 schedules, storage and unlogged actuators confound causality.",
            "Held-action model arm holds only changed actuator at 30-min pre median, with all other recorded future forcing unchanged. Difference between model arms is an internal sensitivity, not the measured device effect.",
            "Times are local workbook times. Origin is the sample before the first changed recorded sample. A reported 5-min arrival is first-bin, actual switch timing is unresolved.",
            "AH derived from T and RH in both arms, not a separately measured variable. CO2 not scored here because dosing is unavailable.",
            "Direction confusions only count observed changes exceeding fixed bands; 'flat' is neither agreement nor reversal. Half response only at same-sign measured/model events that also meet plateau and pretrend tests; undefined otherwise. No causal time constant."
        ],
        "policy":{
            "equipment_fields":DEVICE_FIELDS,
            "30min_pre_and_other_device_max_span":CONTROL_SPAN,
            "onset_sample_min_step":ONSET_STEP,"sustained_final_min_displacement":ACTION_STEP,
            "pre_slots":PRE,"primary_window_slots":SHORT,"optional_window_slots":LONG,
            "max_weather_span":{"outdoor_T_C":1.5,"outdoor_AH_g_m3":1.2,
                "global_W_m2":100,"wind_m_s":2.5,"sky_longwave_W_m2":35},
            "led_max_outdoor_W_m2":10,"no_rain_above_logged_value":.5,
            "marked_change_band":dict(zip(VARIABLES,DIRECTION_BAND)),
            "warmup_events_excluded":len(all_events)-len(choices),
        },
        "candidate_edge_reject_counts_not_episode_counts":rejected,
        "num_events":len(episodes), "summary":summarize(episodes), "episodes":episodes,
    }
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for d, parts in result["summary"].items():
        print(d)
        for action, horizons in parts.items():
            s=horizons.get(30)
            if s:
                print(action,s["n"],s["n_days"],[
                    tuple(round(v,3) if isinstance(v,float) else v for v in
                          (z["obs_median_delta"],z["replay_median_delta"],z["replay_delta_rmse"],
                           z["persistence_delta_rmse"],z["marked_sign_hit"],z["marked_n"]))
                    for z in (s[x] for x in VARIABLES)])
    print("events",len(episodes),"reject_edges",rejected)


if __name__=="__main__":
    main()

