"""Generate hourly synchronized JSON datasets for AGC #1 (2018 Cucumber), AGC #2 (2019-20 Cherry Tomato),
and AGC #3 (2022 Lettuce Exp 1 & Exp 2) so six_compartments.html can switch across all 4 editions seamlessly.

Key rigor guarantees:
1. Genuine measured energy (heat_act, led_act) loaded from AGC #1 ResourceCalculations.csv (kWh/m2/day)
   and AGC #2 Resources.csv (Heat_cons MJ/m2/day / 3.6, ElecHigh+ElecLow kWh/m2/day).
2. Exact team-specific harvest dates & plant density schedules for AGC #3 Lettuce (Final Harvest cell B1).
3. Real measured CO2air fed into decoupled crop photosynthesis so CO2 fertilization differences are preserved.
4. Edition-level microclimate + IISI + crop calibration is performed STRICTLY on each edition's Reference
   compartment ONLY; the other teams are cross-compartment evaluations.
"""

from __future__ import annotations

import csv
from dataclasses import asdict, replace
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from greenhouse_digital_twin.control.iisi_climate_computer import (
    HoogendoornIISIComputer,
    IISIParams,
    IISISetpoints,
)
from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, exchange_inputs, solve_cover_node,
    MicroclimateParams,
    StandardizedRow,
    _abs_hum,
    _rh_from_ah,
)
from greenhouse_digital_twin.physics.agc_time import slot, coverage
from tools.agc_daily_dose import reconstruct, daily_totals
from tools.benchmark_four_editions import _f, load_agc1, load_agc2, load_agc3

OUT_DIR = ROOT / "docs" / "site" / "vendor"
PALETTE = ["#0284c7", "#14805a", "#9333ea", "#475569", "#ea580c", "#ca8a04"]


def _load_agc1_energy() -> dict[str, dict[int, tuple[float, float]]]:
    """Load real daily cumulative heating & lamp electricity [kWh/m2] from ResourceCalculations.csv."""
    root = ROOT / "agc_editions_1_2_3" / "agc1_2018" / "extracted"
    out: dict[str, dict[int, tuple[float, float]]] = {}
    for d in sorted(root.iterdir()):
        p = d / "ResourceCalculations.csv"
        if not d.is_dir() or not p.exists():
            continue
        cum_h = 0.0
        cum_l = 0.0
        day_map: dict[int, tuple[float, float]] = {}
        with open(p, encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                t = _f(row.get("time"))
                if t is None:
                    continue
                cum_h += max(0.0, (_f(row.get("Heating_Energy"), 0.0) or 0.0) / 3.6)
                cum_l += max(0.0, _f(row.get("Electricity_Lamp"), 0.0) or 0.0)
                day_map[int(math.floor(t))] = (cum_h, cum_l)
        out[d.name] = day_map
    return out


def _load_agc2_energy() -> dict[str, dict[int, tuple[float, float]]]:
    """Load reported daily heating proxy (MJ/m2 -> kWh/m2) and lamp electricity from Resources.csv."""
    root = ROOT / "agc_editions_1_2_3" / "agc2_2019" / "extracted"
    out: dict[str, dict[int, tuple[float, float]]] = {}
    for d in sorted(root.iterdir()):
        p = d / "Resources.csv"
        if not d.is_dir() or not p.exists():
            continue
        cum_h = 0.0
        cum_l = 0.0
        day_map: dict[int, tuple[float, float]] = {}
        with open(p, encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                t = _f(row.get("%Time ") or row.get("%Time") or row.get("%time"))
                if t is None:
                    continue
                cum_h += max(0.0, (_f(row.get("Heat_cons"), 0.0) or 0.0) / 3.6)
                el_hi = max(0.0, _f(row.get("ElecHigh"), 0.0) or 0.0)
                el_lo = max(0.0, _f(row.get("ElecLow"), 0.0) or 0.0)
                cum_l += el_hi + el_lo
                day_map[int(math.floor(t))] = (cum_h, cum_l)
        out[d.name] = day_map
    return out


def _lookup_cum_energy(ts: str, day_map: dict[int, tuple[float, float]] | None) -> tuple[float, float] | None:
    if not day_map or not ts.startswith("d"):
        return None
    try:
        serial = float(ts[1:])
    except ValueError:
        return None
    if not math.isfinite(serial):
        return None
    d_int = int(math.floor(serial))
    frac = serial - d_int
    previous = day_map.get(d_int - 1)
    if previous is None:
        earlier = [k for k in day_map if k < d_int]
        previous = day_map[max(earlier)] if earlier else (0.0, 0.0)
    if d_int in day_map:
        cur_h, cur_l = day_map[d_int]
        prev_h, prev_l = previous
        return prev_h + frac * (cur_h - prev_h), prev_l + frac * (cur_l - prev_l)
    # Hold the last reported total across days without resource data.
    return previous


def _sim_core(
    rows: list[StandardizedRow],
    hw_key: str,
    crop_name: str,
    params: MicroclimateParams,
    iisi_params: IISIParams,
    k_tr: float | None,
    k_yield: float | None,
    has_vip: bool,
    closed_loop: bool,
    energy_day_map: dict[int, tuple[float, float]] | None = None,
    collect_hourly: bool = True,
    dt_s: float = 300.0,
    *,
    on_scored_step=None,
):
    hw = EDITION_HARDWARE_SPECS[hw_key]
    ckw = {}
    if k_tr is not None:
        ckw["k_tr"] = k_tr
    if k_yield is not None:
        ckw["k_yield"] = k_yield
    crop = create_crop_model(crop_name, **ckw)

    T = rows[0].t_air
    T_mass = T
    T_pipe_eff = max(T, rows[0].pipe_low)
    T_grow_eff = max(T, rows[0].pipe_grow)
    ah = _abs_hum(T, rows[0].rh_air)
    co2 = rows[0].co2_air if (rows[0].co2_air is not None and 250 <= rows[0].co2_air <= 1800) else 450.0
    t_adj = hw.default_t_adj_c
    adj_alpha = 1.0 - math.exp(-dt_s / (5.0 * 86400.0))

    iisi = HoogendoornIISIComputer(params=iisi_params)
    iisi.state.lee_vent_pct = rows[0].vent_lee * 100.0
    iisi.state.wind_vent_pct = rows[0].vent_wind * 100.0
    iisi.state.pipe_temp_c = rows[0].pipe_low
    iisi.state.pump_on = rows[0].pipe_low > 15.0
    iisi.state.energy_screen_pct = rows[0].en_scr * 100.0
    iisi.state.blackout_screen_pct = rows[0].blk_scr * 100.0

    se_t = se_rh = se_par = se_co2 = se_vl = se_tp = se_es = se_bs = 0.0
    n_t = n_par = n_co2 = 0
    cum_heat_sim = 0.0
    cum_led_sim = 0.0
    cum_heat_obs_pipe = 0.0
    cum_led_obs = 0.0
    hourly = []
    stride = 12
    last_yield = 0.0

    for i, r in enumerate(rows):
        tick = slot(r.ts) - slot(rows[0].ts)
        day_elapsed = tick / 288.0
        rh_cur = _rh_from_ah(T, ah)
        if 10.0 <= r.heat_sp <= 28.0 and 12.0 <= r.vent_lee_sp <= 32.0:
            sp_mid = 0.5 * (r.heat_sp + r.vent_lee_sp)
            t_adj += adj_alpha * (max(14.5, min(23.5, sp_mid)) - t_adj)

        iisi_act = None
        if has_vip:
            iisi_act = iisi.step(
                t_air_c=T if closed_loop else r.t_air,
                rh_pct=rh_cur if closed_loop else r.rh_air,
                co2_ppm=co2 if closed_loop else (r.co2_air or 500.0),
                t_out_c=r.t_out,
                wind_m_s=r.wind,
                is_raining=r.rain > 0.5,
                global_rad_w_m2=r.rad,
                setpoints=IISISetpoints(
                    heating_temp_c=r.heat_sp,
                    vent_lee_temp_c=r.vent_lee_sp,
                    vent_wind_temp_c=r.vent_wind_sp,
                    min_lee_vent_pct=r.min_lee_vent,
                    min_pipe_temp_c=r.min_pipe_temp,
                    hd_setpoint_gm3=r.hd_sp,
                    energy_screen_pct=r.en_scr_sp,
                    blackout_screen_pct=r.blk_scr_sp,
                    led_pct=r.led_sp,
                ),
                dt_s=dt_s,
            )

        if closed_loop and iisi_act is not None:
            vl = iisi_act.lee_vent_pct / 100.0
            vw = iisi_act.wind_vent_pct / 100.0
            tp = iisi_act.pipe_temp_c
            tpg = r.pipe_grow if hw.has_grow_pipe else 0.0
            se = iisi_act.energy_screen_pct / 100.0
            sb = iisi_act.blackout_screen_pct / 100.0
            led = iisi_act.led_pct / 100.0
        else:
            vl, vw, tp, tpg, se, sb, led = r.vent_lee, r.vent_wind, r.pipe_low, r.pipe_grow, r.en_scr, r.blk_scr, r.led

        par_sim, par_canopy, g_vent, u_eff, q_sol = exchange_inputs(hw, params, r, day_elapsed, se, sb, led, vl, vw)
        ah_sat = _abs_hum(T, 100.0)
        hd = max(0.0, ah_sat - ah)
        # In decoupled mode, pass real measured CO2air when available so crop photosynthesis sees true CO2 enrichment
        co2_for_crop = (
            r.co2_air
            if (not closed_loop and r.co2_air is not None and 250.0 <= r.co2_air <= 1800.0)
            else co2
        )
        crop_out = crop.step(
            t_air_c=T, hd_gm3=hd, co2_ppm=co2_for_crop, par_canopy_umol=par_canopy,
            density=r.density, growing_area_ratio=hw.growing_area_ratio,
            day_elapsed=day_elapsed, dt_s=dt_s,
        )
        last_yield = crop_out.yield_value

        T_pipe_eff = tp if tp > 15.0 else T + (T_pipe_eff - T) * math.exp(-dt_s / 1500.0)
        q_pipe = params.k_pipe_low * max(0.0, T_pipe_eff - T)
        if hw.has_grow_pipe:
            T_grow_eff = tpg if tpg > 15.0 else T + (T_grow_eff - T) * math.exp(-dt_s / 1200.0)
            q_pipe += params.k_pipe_grow * max(0.0, T_grow_eff - T)

        q_led = led * hw.lamp_max_elec_w_m2 * hw.lamp_heat_frac
        q_sky = params.k_sky * r.heat_em * (1.0 - 0.65 * se) * (1.0 - 0.75 * sb)

        m_fog = min(0.0611, params.k_fog * (hd - (r.hd_sp + 2.5))) if (r.hd_sp > 0.5 and hd > r.hd_sp + 2.5) else 0.0
        q_lat = 2450.0 * (crop_out.transpiration_g_m2_s + m_fog)

        u_scale_eff = params.u_cov_scale * (params.u_cov / 3.875)
        q_cov, m_cond, t_cov, _t_sky = solve_cover_node(
            T, ah, r.t_out, r.rh_out, r.wind, r.heat_em, se, sb, u_scale_eff
        )
        u_lin = q_cov / (T - t_cov) if abs(T - t_cov) > 0.1 else 2.5 * u_scale_eff
        u_lin = max(0.3, min(15.0, u_lin))
        g_th = u_lin + 1200.0 * g_vent + params.u_adj + params.h_mass
        T_eq = (
            u_lin * t_cov + 1200.0 * g_vent * r.t_out + params.u_adj * t_adj
            + params.h_mass * T_mass + q_sol * 0.72 + q_pipe + q_led - q_lat
        ) / max(1.0, g_th)
        T += (1.0 - math.exp(-g_th * dt_s / params.cap_th)) * (T_eq - T)
        T_mass += (q_sol * 0.28 + params.h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)) * dt_s / params.cap_mass

        ah_out = _abs_hum(r.t_out, r.rh_out)
        ah = max(1.0, ah + (1.0 - math.exp(-g_vent * dt_s / params.h_mean)) * (ah_out + (crop_out.transpiration_g_m2_s + m_fog - m_cond) / max(1e-4, g_vent) - ah))
        rh_sim = _rh_from_ah(T, ah)

        co2_in = (r.co2_dose * 1000.0 / dt_s) * 545.0
        co2_upt = crop_out.co2_uptake_g_m2_s * 545.0
        g_c = max(0.00045, g_vent * params.k_co2_v)
        co2 = max(280.0, min(1500.0, co2 + (1.0 - math.exp(-g_c * dt_s / params.h_mean)) * (420.0 + (co2_in - co2_upt) / g_c - co2)))

        cum_heat_sim += q_pipe * dt_s / 3.6e6
        cum_led_sim += (led * hw.lamp_max_elec_w_m2) * dt_s / 3.6e6
        # Fallback observed pipe energy when edition has no separate Resource CSV (AGC #3)
        q_pipe_obs = params.k_pipe_low * max(0.0, r.pipe_low - r.t_air) if r.pipe_low > 15.0 else 0.0
        cum_heat_obs_pipe += q_pipe_obs * dt_s / 3.6e6
        cum_led_obs += (r.led * hw.lamp_max_elec_w_m2) * dt_s / 3.6e6

        if r.imputed:
            continue
        if on_scored_step is not None:
            on_scored_step(r, T, rh_sim, ah, co2, par_sim)
        se_t += (T - r.t_air) ** 2
        se_rh += (rh_sim - r.rh_air) ** 2
        n_t += 1
        if r.par_in is not None:
            se_par += (par_sim - r.par_in) ** 2
            n_par += 1
        if r.co2_air is not None and 250 <= r.co2_air <= 1800:
            se_co2 += (co2 - r.co2_air) ** 2
            n_co2 += 1
        if iisi_act is not None:
            se_vl += (iisi_act.lee_vent_pct - r.vent_lee * 100.0) ** 2
            se_tp += (iisi_act.pipe_temp_c - r.pipe_low) ** 2
            se_es += (iisi_act.energy_screen_pct - r.en_scr * 100.0) ** 2
            se_bs += (iisi_act.blackout_screen_pct - r.blk_scr * 100.0) ** 2

        if collect_hourly and (tick % stride == 0 or i == len(rows) - 1):
            if not closed_loop:
                e_meas = _lookup_cum_energy(r.ts, energy_day_map)
                h_act_val = e_meas[0] if e_meas is not None else cum_heat_obs_pipe
                l_act_val = e_meas[1] if e_meas is not None else cum_led_obs
                hourly.append({
                    "ts": r.ts,
                    "t_act": round(r.t_air, 2),
                    "t_sim": round(T, 2),
                    "t_out": round(r.t_out, 2),
                    "rh_act": round(r.rh_air, 1),
                    "rh_sim": round(rh_sim, 1),
                    "rh_out": round(r.rh_out, 1),
                    "par_act": round(r.par_in, 1) if r.par_in is not None else 0.0,
                    "par_sim": round(par_sim, 1),
                    "par_out": round(r.par_out, 1),
                    "co2_act": round(r.co2_air, 0) if r.co2_air is not None else 420.0,
                    "co2_sim": round(co2, 0),
                    "dens": round(r.density, 1),
                    "vl_act": round(r.vent_lee * 100.0, 1),
                    "vl_sim": round(iisi_act.lee_vent_pct, 1) if iisi_act else round(r.vent_lee * 100.0, 1),
                    "pipe": round(r.pipe_low, 1),
                    "tp_sim": round(iisi_act.pipe_temp_c, 1) if iisi_act else round(r.pipe_low, 1),
                    "se": round(r.en_scr * 100.0, 0),
                    "se_sim": round(iisi_act.energy_screen_pct, 1) if iisi_act else round(r.en_scr * 100.0, 0),
                    "sb": round(r.blk_scr * 100.0, 0),
                    "sb_sim": round(iisi_act.blackout_screen_pct, 1) if iisi_act else round(r.blk_scr * 100.0, 0),
                    "heat_act": round(h_act_val, 1),
                    "heat_sim": round(cum_heat_sim, 1),
                    "led_act": round(l_act_val, 1),
                    "led_sim": round(cum_led_sim, 1),
                    "yield_m2": round(crop_out.yield_value, 2),
                    "fw_pot": round(crop_out.yield_value, 1),
                })
            else:
                hourly.append({
                    "t_cl": round(T, 2),
                    "rh_cl": round(rh_sim, 1),
                    "par_cl": round(par_sim, 1),
                    "co2_cl": round(co2, 0),
                    "vl_cl": round(vl * 100.0, 1),
                    "tp_cl": round(tp, 1),
                    "se_cl": round(se * 100.0, 1),
                    "sb_cl": round(sb * 100.0, 1),
                    "heat_cl": round(cum_heat_sim, 1),
                    "led_cl": round(cum_led_sim, 1),
                    "yield_cl": round(crop_out.yield_value, 2),
                    "fw_pot_cl": round(crop_out.yield_value, 1),
                })

    rmse = {
        "t": round(math.sqrt(se_t / max(1, n_t)), 2),
        "rh": round(math.sqrt(se_rh / max(1, n_t)), 2),
        "par": round(math.sqrt(se_par / max(1, n_par)), 1) if n_par > 0 else 0.0,
        "co2": round(math.sqrt(se_co2 / max(1, n_co2)), 1) if n_co2 > 0 else 0.0,
    }
    iisi_err = {
        "lee_vent_rmse": round(math.sqrt(se_vl / max(1, n_t)), 1),
        "pipe_temp_rmse": round(math.sqrt(se_tp / max(1, n_t)), 1),
        "energy_screen_rmse": round(math.sqrt(se_es / max(1, n_t)), 1),
        "blackout_screen_rmse": round(math.sqrt(se_bs / max(1, n_t)), 1),
    }
    return rmse, iisi_err, hourly, last_yield


def calibrate_edition_on_reference(
    ref_rows: list[StandardizedRow],
    ref_yield_act: float,
    hw_key: str,
    crop_name: str,
    has_vip: bool,
) -> tuple[MicroclimateParams, IISIParams, float, float]:
    """Calibrate lightweight microclimate + IISI + crop scalars STRICTLY on Reference ONLY."""
    params = MicroclimateParams()
    iisi_p = IISIParams()
    base_crop = create_crop_model(crop_name)
    k_tr = base_crop.k_tr
    k_yield = base_crop.k_yield

    # Preserve native interval totals and control timing.
    cal_rows, cal_dt = ref_rows, 300.0

    def eval_micro(p: MicroclimateParams, ktr: float) -> float:
        r, _, _, _ = _sim_core(cal_rows, hw_key, crop_name, p, iisi_p, ktr, k_yield, False, False, None, False, cal_dt)
        return r["t"] + 0.10 * r["rh"]

    # 2 rounds of coordinate search over 5 physical scalars (bounded to realistic Venlo envelopes)
    # Official Bleiswijk rail-pipe heat emission is fixed at 2.0 W/m2/K (AGC #4 tech doc p.25);
    # only calibrate overhead grow-pipe coefficient when installed (AGC #1 & #2) to eliminate heat/solar compensation.
    params = replace(params, k_pipe_low=2.0)
    # Score the feasible starting point, not the discarded unconstrained setup.
    best_loss = eval_micro(params, k_tr)
    bounds = {
        "u_cov": (2.8, 8.5),
        "k_vent": (0.005, 0.060),
        "tau_sol": (0.18, 0.72),
    }
    if EDITION_HARDWARE_SPECS[hw_key].has_grow_pipe:
        bounds["k_pipe_grow"] = (0.40, 1.80)
    for step_mult in (0.20, 0.08):
        for attr, (lo, hi) in bounds.items():
            cur = getattr(params, attr)
            for cand in (max(lo, cur * (1.0 - step_mult)), min(hi, cur * (1.0 + step_mult))):
                p_try = replace(params, **{attr: cand})
                loss = eval_micro(p_try, k_tr)
                if loss < best_loss - 1e-4:
                    best_loss = loss
                    params = p_try
        for cand_tr in (max(0.35, k_tr * (1.0 - step_mult)), min(2.8, k_tr * (1.0 + step_mult))):
            loss = eval_micro(params, cand_tr)
            if loss < best_loss - 1e-4:
                best_loss = loss
                k_tr = cand_tr

    # Calibrate IISI controller gains on Reference ONLY (when VIP setpoints exist)
    if has_vip:
        def eval_iisi(ip: IISIParams) -> float:
            _, ie, _, _ = _sim_core(cal_rows, hw_key, crop_name, params, ip, k_tr, k_yield, True, False, None, False, cal_dt)
            return 0.55 * ie["lee_vent_rmse"] + 0.45 * ie["pipe_temp_rmse"]

        best_il = eval_iisi(iisi_p)
        ibounds = {
            "kp_temp": (5.0, 32.0),
            "dt_out_comp": (0.01, 0.22),
            "kp_pipe": (8.0, 42.0),
            "pipe_bias_c": (-4.0, 14.0),
            "kp_hd": (4.0, 30.0),
        }
        for step_mult in (0.30, 0.12):
            for attr, (lo, hi) in ibounds.items():
                cur = getattr(iisi_p, attr)
                delta = max(0.5 if attr == "pipe_bias_c" else 0.01, abs(cur) * step_mult)
                for cand in (max(lo, cur - delta), min(hi, cur + delta)):
                    ip_try = replace(iisi_p, **{attr: cand})
                    loss = eval_iisi(ip_try)
                    if loss < best_il - 1e-4:
                        best_il = loss
                        iisi_p = ip_try

    # Calibrate crop k_yield on Reference ONLY (1-shot proportional scaling, 2 iterations for nonlinear Van Henten)
    if ref_yield_act > 0:
        for _ in range(3):
            _, _, _, y_sim = _sim_core(ref_rows, hw_key, crop_name, params, iisi_p, k_tr, k_yield, False, False, None, False)
            if y_sim > 1e-4:
                ratio = ref_yield_act / y_sim
                k_yield *= (ratio ** 0.85) if crop_name == "lettuce" else ratio

    return params, iisi_p, k_tr, k_yield


def _pearson(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 3:
        return 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 1e-9 else 0.0


def build_edition(
    filename: str,
    meta: dict,
    hw_key: str,
    crop_name: str,
    data: dict,
    has_vip: bool,
    energy_maps: dict[str, dict[int, tuple[float, float]]] | None = None,
):
    # Find Reference compartment for Reference-only calibration
    ref_key = next((k for k in data if "ref" in k.lower()), None)
    assert ref_key is not None, f"No Reference compartment found in {filename}"
    ref_rows, ref_y_act = data[ref_key]
    params, iisi_p, k_tr, k_yield = calibrate_edition_on_reference(ref_rows, ref_y_act, hw_key, crop_name, has_vip)
    print(
        f"\n=== {filename} (Ref-only cal on {ref_key}) ===\n"
        f"  micro: u_cov={params.u_cov:.2f} k_vent={params.k_vent:.3f} tau_sol={params.tau_sol:.3f} k_pipe={params.k_pipe_low:.2f} k_tr={k_tr:.2f} k_yield={k_yield:.5f}\n"
        f"  iisi : kp_T={iisi_p.kp_temp:.1f} dt_comp={iisi_p.dt_out_comp:.3f} kp_pipe={iisi_p.kp_pipe:.1f} bias={iisi_p.pipe_bias_c:.1f}"
    )

    meta.update(step_s=300, calibration_team=ref_key, micro=asdict(params), iisi=asdict(iisi_p),
                k_tr=k_tr, k_yield=k_yield, mode="conditional replay",
                energy_source="daily resources" if energy_maps else "pipe and lamp proxy")
    out = {"meta": meta, "teams": {}}
    y_sims, y_acts = [], []
    for idx, (tname, (rows, y_act)) in enumerate(data.items()):
        if not rows:
            continue
        if hw_key == "agc1_cucumber":
            rows = reconstruct(rows, daily_totals(tname))
        emap = energy_maps.get(tname) if energy_maps else None
        rmse_dec, iisi_dec, hourly, y_dec = _sim_core(
            rows, hw_key, crop_name, params, iisi_p, k_tr, k_yield, has_vip, False, emap, True
        )
        rmse_cl = None
        if has_vip:
            r_cl, i_cl, h_cl, _ = _sim_core(
                rows, hw_key, crop_name, params, iisi_p, k_tr, k_yield, True, True, emap, True
            )
            for a, b in zip(hourly, h_cl):
                a.update(b)
            rmse_cl = {**r_cl, **i_cl}

        # Build density schedule transitions for display
        dens_sched = [{"date": rows[0].ts[:10], "density": round(rows[0].density, 1)}]
        for r in rows:
            if abs(r.density - dens_sched[-1]["density"]) >= 0.9:
                dens_sched.append({"date": r.ts[:10], "density": round(r.density, 1)})

        tid = tname.lower().replace("(", "_").replace(")", "").replace(" ", "_")
        out["teams"][tid] = {
            "id": tid,
            "name": tname,
            "color": PALETTE[idx % len(PALETTE)],
            "start": rows[0].ts[:10],
            "end": rows[-1].ts[:10],
            "days": round((slot(rows[-1].ts)-slot(rows[0].ts)+1)/288),
            "coverage": {**coverage(r.ts for r in rows if not r.imputed),
                         "filled_steps": sum(r.imputed for r in rows)},
            "density_schedule": dens_sched,
            "official_harvest": {"yield_act": round(y_act, 2), "unit": meta["yield_unit"]},
            "rmse_full": rmse_dec,
            "rmse_cl": rmse_cl,
            "iisi_err": iisi_dec,
            "series": hourly,
        }
        y_sims.append(hourly[-1]["yield_m2"])
        y_acts.append(y_act)
        tag = "REF" if tname == ref_key else "EVAL"
        print(
            f"  [{tag:5s}] {tname:18s}: Dec T={rmse_dec['t']:.2f}C RH={rmse_dec['rh']:.1f}pp | "
            f"VL={iisi_dec['lee_vent_rmse']:.1f}% TP={iisi_dec['pipe_temp_rmse']:.1f}C | "
            f"CL_T={rmse_cl['t'] if rmse_cl else 'N/A'} | "
            f"Heat={hourly[-1]['heat_act']}/{hourly[-1]['heat_sim']} LED={hourly[-1]['led_act']}/{hourly[-1]['led_sim']} | "
            f"Y={hourly[-1]['yield_m2']:.1f}/{y_act:.1f}"
        )

    r_corr = _pearson(y_sims, y_acts)
    print(f"  >> Yield Pearson r across 6 teams = {r_corr:+.3f}")
    p = OUT_DIR / filename
    p.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"  >> Wrote {p} ({p.stat().st_size / 1024.0:.1f} KB)")


def main(edition=None):
    if edition not in (None,"agc1","agc2","agc3_exp1","agc3_exp2"):
        raise ValueError(edition)
    e1 = _load_agc1_energy()
    e2 = _load_agc2_energy()

    if edition in (None, "agc1"):
        build_edition(
            "agc1_full_cycle.json",
            {
                "edition_id": "agc1",
                "dose_source": "historical daily totals, lit intervals first, capped at 0.0128 kg/m²/h",
                "title": "第 1 届 (2018 · 黄瓜)",
                "crop_label": "高架黄瓜",
                "period": "2018-08 ~ 2018-12 (114天)",
                "facility": "96 m² Venlo · 有效种植 65% · 轨管+生长管",
                "yield_unit": "kg/m²",
                "yield_col_title": "累计鲜果 模/实",
                "has_par": False,
                "has_closed_loop": True,
            },
            "agc1_cucumber", "cucumber", load_agc1(), True, e1,
        )
    if edition in (None, "agc2"):
        build_edition(
            "agc2_full_cycle.json",
            {
                "edition_id": "agc2",
                "dose_source": "recorded hourly rate divided by 12",
                "title": "第 2 届 (2019–20 · 樱桃番茄)",
                "crop_label": "高架樱桃番茄",
                "period": "2019-12 ~ 2020-05 (165天)",
                "facility": "96 m² Venlo · 有效种植 65% · 轨管+生长管",
                "yield_unit": "kg/m²",
                "yield_col_title": "累计鲜果 模/实",
                "has_par": True,
                "has_closed_loop": True,
            },
            "agc2_cherry_tomato", "cherry_tomato", load_agc2(), True, e2,
        )
    if edition in (None, "agc3_exp1"):
        build_edition(
            "agc3_exp1_full_cycle.json",
            {
                "edition_id": "agc3_exp1",
                "title": "第 3 届冬季 (2022 · 生菜)",
                "crop_label": "水培生菜 (冬)",
                "period": "2022-01 ~ 2022-03 (按队采收)",
                "facility": "96 m² Venlo · 有效种植 16.7% · Van Henten模型",
                "yield_unit": "g/颗",
                "yield_col_title": "单株鲜重 模/实",
                "has_par": True,
                "has_closed_loop": True,
            },
            "agc3_lettuce", "lettuce",
            load_agc3(ROOT / "agc_editions_1_2_3" / "agc3_2022" / "1st Experiment" / "1st Experiment" / "TimeSeries_1stExperiment"),
            True, None,
        )
    if edition in (None, "agc3_exp2"):
        exp2_root = ROOT / "agc_editions_1_2_3" / "agc3_2022" / "2nd Experiment" / "2nd Experiment" / "TimeSeries"
        exp2_data = load_agc3(exp2_root, align_clock=True)
        from tools.agc3_weather_timing_gate import (
            RELEASE as AGC3_RELEASE,
            SUMMER as AGC3_SUMMER,
            SUMMER_V1_SHA256,
            load_agc3_weather,
        )
        wpath = exp2_root / "Weather.xlsx"
        if not wpath.exists():
            wpath = exp2_root.parent / "Weather.xlsx"
        aligned_weather = load_agc3_weather(
            wpath, campaign=AGC3_SUMMER, release_doi=AGC3_RELEASE
        ).aligned(expected_sha256=SUMMER_V1_SHA256)
        aligned_exp2 = {}
        for tname, (rows, y_act) in exp2_data.items():
            aligned_rows = []
            for r in rows:
                at = aligned_weather.get(r.ts)
                aligned_rows.append(replace(r, **at.fields()) if at is not None else r)
            aligned_exp2[tname] = (aligned_rows, y_act)
        build_edition(
            "agc3_exp2_full_cycle.json",
            {
                "edition_id": "agc3_exp2",
                "weather_alignment": "wur-v1-summer-plus-one-day (SHA-256 verified)",
                "title": "第 3 届夏季 (2022 · 生菜)",
                "crop_label": "水培生菜 (夏)",
                "period": "2022-05 ~ 2022-06 (按队采收)",
                "facility": "96 m² Venlo · 有效种植 16.7% · Van Henten模型",
                "yield_unit": "g/颗",
                "yield_col_title": "单株鲜重 模/实",
                "has_par": True,
                "has_closed_loop": True,
            },
            "agc3_lettuce", "lettuce",
            aligned_exp2,
            True, None,
        )


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv)>1 else None)
