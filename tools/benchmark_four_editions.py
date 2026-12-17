"""Four-Edition (30-Compartment) Cross-Crop & Cross-Season Benchmark.

Validates the modular separation of:
1. ONE shared Venlo 96 m2 Microclimate Core (parameters frozen at AGC #4 Reference)
2. Edition HardwareSpecs from the 4 official MDPI Sensors papers & ReadMes
3. Four pluggable CropModels (Cucumber, Cherry Tomato, Lettuce, Dwarf Tomato),
   each fine-tuned ONLY on its edition's Reference compartment (2 crop scalars: k_tr, k_yield)
   and evaluated across the other compartments.
"""

from __future__ import annotations

from bisect import bisect_right
import csv
import datetime
from dataclasses import replace
import json
import math
from pathlib import Path
import sys
import openpyxl

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from greenhouse_digital_twin.crop.crop_models import (
    CherryTomatoCropModel,
    CucumberCropModel,
    DwarfTomatoCropModel,
    LettuceCropModel,
    create_crop_model,
)
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS,
    MicroclimateParams,
    StandardizedRow,
    UniversalMicroclimateSimulator,
)
from tools.build_six_teams_full_cycle import (
    OFFICIAL_HARVEST as AGC4_HARVEST,
    TEAMS as AGC4_TEAMS,
    load_team as load_agc4_raw,
    load_weather as load_agc4_weather,
)


from greenhouse_digital_twin.physics.agc_time import slot


def agc2_interval_dose(rate):
    # Despite the ReadMe area label, sum(rate)/12 agrees with Resources.CO2_cons
    # to <0.1% in all six raw files. Values are hourly, per square metre.
    return max(0.0, _f(rate, 0.0)) / 12.0


def fill_short_gaps(rows):
    """Forward hold up to 10 minutes, never invent a metered dose or observation."""
    result = []
    for row in rows:
        if result:
            prev = result[-1]
            start = slot(prev.ts)
            missing = slot(row.ts) - start - 1
            if 0 < missing <= 2:
                for j in range(1, missing+1):
                    dt = datetime.datetime(1899,12,30) + datetime.timedelta(minutes=5*(start+j))
                    ts = f"d{(start+j)/288:.7f}" if prev.ts.startswith("d") else dt.strftime("%Y-%m-%d %H:%M")
                    result.append(replace(prev, ts=ts, imputed=True, co2_dose=0.0, co2_air=None, par_in=None))
        result.append(row)
    return result


def _temperature_jump_limit_exceeded(
    previous: tuple[int, float] | None, tick: int, air_temperature: float
) -> bool:
    """Apply the 6 C/5 min gate over elapsed time, not over accepted row count."""
    if previous is None:
        return False
    previous_tick, previous_temperature = previous
    return abs(air_temperature - previous_temperature) > 6.0 * max(1, tick - previous_tick)


def _f(v, default=None):
    try:
        x = float(v)
        return x if math.isfinite(x) else default
    except (TypeError, ValueError):
        return default


def _norm_dt(v):
    if isinstance(v, datetime.datetime):
        return v.replace(second=0, microsecond=0).strftime("%Y-%m-%d %H:%M")
    if isinstance(v, str):
        s = v.strip()
        for fmt in ("%d-%m-%Y %H:%M", "%d-%m-%Y %H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
            try:
                return datetime.datetime.strptime(s, fmt).strftime("%Y-%m-%d %H:%M")
            except ValueError:
                pass
    return None


def _read_xlsx_dicts(path: Path) -> list[dict]:
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb.active
    it = ws.iter_rows(values_only=True)
    hdr = [str(c).strip() if c is not None else f"col_{i}" for i, c in enumerate(next(it))]
    rows = []
    for r in it:
        if r is None or r[0] is None:
            continue
        if isinstance(r[0], str) and r[0].startswith("["):
            continue
        rows.append(dict(zip(hdr, r)))
    wb.close()
    return rows


# ----------------- Loaders for all 4 AGC editions -----------------

def load_agc1() -> dict[str, tuple[list[StandardizedRow], float]]:
    root = ROOT / "agc_editions_1_2_3" / "agc1_2018" / "extracted"
    weather = {}
    with open(root / "meteo.csv", "r", encoding="utf-8-sig") as fh:
        for i, row in enumerate(csv.DictReader(fh)):
            key = round((43326.0 + i / 288.0) * 288.0)
            t_out = _f(row.get("Tout"))
            rh_out = _f(row.get("Rhout"))
            rad = _f(row.get("Iglob"), 0.0)
            par_out = _f(row.get("PARout"), rad * 2.05)
            wind = _f(row.get("Windsp"), 2.0)
            rain = _f(row.get("Rain"), 0.0)
            pyr = _f(row.get("Pyrgeo"), -25.0)
            if t_out is not None and rh_out is not None:
                weather[key] = (t_out, max(10.0, min(100.0, rh_out)), max(0.0, rad), max(0.0, par_out), max(0.1, wind), 1.0 if rain > 0.1 else 0.0, max(-120.0, min(10.0, pyr)))

    out = {}
    for d in sorted(root.iterdir()):
        if not d.is_dir() or not (d / "Greenhouse_climate.csv").exists():
            continue
        prod_rows = list(csv.DictReader(open(d / "Production.csv", encoding="utf-8-sig")))
        y_act = _f(prod_rows[-1].get("Total_Prod_cum"), 0.0) if prod_rows else 0.0
        vip_map = _load_agc1_vip(d / "vip.csv")
        rows = []
        previous_temperature = None
        with open(d / "Greenhouse_climate.csv", "r", encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                tval = _f(row.get("GHtime"))
                if tval is None:
                    continue
                key = round(tval * 288.0)
                if key not in weather:
                    continue
                ta = _f(row.get("Tair"))
                rh = _f(row.get("RHair"))
                if ta is None or rh is None or ta < 10.0 or ta > 38.0 or rh < 15.0 or rh > 100.0:
                    continue
                tick = key
                if _temperature_jump_limit_exceeded(previous_temperature, tick, ta):
                    continue
                previous_temperature = (tick, ta)
                t_out, rh_out, rad, par_out, wind, rain, pyr = weather[key]
                se = max(0.0, min(100.0, _f(row.get("EnScr"), 0.0))) / 100.0
                sb = max(0.0, min(100.0, _f(row.get("BlackScr"), 0.0))) / 100.0
                vl = max(0.0, min(100.0, _f(row.get("VentLee"), 0.0))) / 100.0
                vw = max(0.0, min(100.0, _f(row.get("Ventwind"), 0.0))) / 100.0
                led = max(0.0, min(100.0, _f(row.get("AssimLight"), 0.0))) / 100.0
                # AGC #1 vip.csv: real per-team heating / vent / min-pipe setpoints (previously hard-coded 20/24 C!)
                v = vip_map.get(key, {})
                is_day = rad > 20.0
                heat_sp = _agc1_pick(v, "heattemp_vip", is_day, 20.0)
                vl_sp = _agc1_pick(v, "ventleew_vip", is_day, heat_sp + 2.0)
                vw_sp = _agc1_pick(v, "ventwind_vip", is_day, vl_sp + 1.5)
                rows.append(StandardizedRow(
                    ts=f"d{tval:.3f}", t_air=ta, rh_air=rh, par_in=None, co2_air=_f(row.get("CO2air")),
                    pipe_low=_f(row.get("PipeLow"), 0.0), pipe_grow=_f(row.get("PipeGrow"), 0.0),
                    en_scr=se, blk_scr=sb, vent_lee=vl, vent_wind=vw, led=led,
                    # HumDef_Vip is in g/kg (ReadMe) -> ~1.2 kg/m3 air density -> g/m3
                    hd_sp=_agc1_pick(v, "humdef_vip", is_day, 2.2) * 1.2, co2_dose=0.0, density=2.0,
                    t_out=t_out, rh_out=rh_out, rad=rad, par_out=par_out, wind=wind, rain=rain, heat_em=pyr,
                    heat_sp=heat_sp, vent_lee_sp=vl_sp, vent_wind_sp=vw_sp,
                    min_lee_vent=_agc1_pick(v, "ventleewmin_vip", is_day, 0.0),
                    min_pipe_temp=_agc1_pick(v, "minpipelow_vip", is_day, 0.0),
                    # AGC #1 has no screen/lamp setpoint logs -> realized position is the best available setpoint
                    en_scr_sp=se * 100.0, blk_scr_sp=sb * 100.0, led_sp=led * 100.0,
                ))
        out[d.name] = (fill_short_gaps(rows), y_act)
    return out


def _load_agc1_vip(path: Path) -> dict[int, dict[str, list[float]]]:
    """Load AGC #1 vip.csv. Most teams have one column per setpoint; AiCU logs 6 VIP periods (_1.._6)."""
    out: dict[int, dict[str, list[float]]] = {}
    if not path.exists():
        return out
    with open(path, "r", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            t = _f(row.get("time"))
            if t is None:
                continue
            rec: dict[str, list[float]] = {}
            for k, val in row.items():
                if k is None or k == "time":
                    continue
                x = _f(val)
                if x is None:
                    continue
                base = k.strip().lower()
                if base[-2:-1] == "_" and base[-1].isdigit():
                    base = base[:-2]
                    rec.setdefault(base, []).append(x)
                    rec.setdefault(base + "#p" + k.strip()[-1], []).append(x)
                else:
                    rec.setdefault(base, []).append(x)
            out[round(t * 288.0)] = rec
    return out


def _agc1_pick(v: dict, key: str, is_day: bool, default: float) -> float:
    """Pick a VIP value. AiCU logs 6 VIP periods (_1.._6) without the period clock -> use the mean of
    all active periods (a day/night split overestimated heating and drove pipe temp RMSE to 43 C)."""
    if key + "#p1" in v or key + "#p2" in v:
        vals = v.get(key)
        if vals:
            return sum(vals) / len(vals)
    vals = v.get(key)
    return vals[0] if vals else default


def load_agc2(*, causal=False) -> dict[str, tuple[list[StandardizedRow], float]]:
    root = ROOT / "agc_editions_1_2_3" / "agc2_2019" / "extracted"
    weather = {}
    with open(root / "Weather" / "Weather.csv", "r", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            tval = _f(row.get("%time"))
            if tval is None:
                continue
            key = round(tval * 288.0)
            t_out = _f(row.get("Tout"))
            rh_out = _f(row.get("Rhout"))
            rad = _f(row.get("Iglob"), 0.0)
            par_out = _f(row.get("PARout"), rad * 2.05)
            wind = _f(row.get("Windsp"), 2.0)
            rain = _f(row.get("Rain"), 0.0)
            pyr = _f(row.get("Pyrgeo"), -25.0)
            if t_out is not None and rh_out is not None:
                weather[key] = (t_out, max(10.0, min(100.0, rh_out)), max(0.0, rad), max(0.0, par_out), max(0.1, wind), 1.0 if rain > 0.1 else 0.0, max(-120.0, min(10.0, pyr)))

    out = {}
    for d in sorted(root.iterdir()):
        if not d.is_dir() or d.name == "Weather":
            continue
        prod_rows = list(csv.DictReader(open(d / "Production.csv", encoding="utf-8-sig")))
        y_act = sum((_f(r.get("ProdA"), 0.0) or 0.0) + (_f(r.get("ProdB"), 0.0) or 0.0) for r in prod_rows)
        # Real stem density trajectory (CropParameters.csv 'stem_dens ', stems/m2: 2.6 -> 8.0)
        stem_pts = []
        if (d / "CropParameters.csv").exists():
            for cr in csv.DictReader(open(d / "CropParameters.csv", encoding="utf-8-sig")):
                tt = _f(cr.get("%Time") or cr.get("%time"))
                sd = _f(cr.get("stem_dens ") or cr.get("stem_dens"))
                if tt is not None and sd is not None and sd > 0:
                    stem_pts.append((tt, sd))
        stem_pts.sort()
        # Screen VIPs: in some compartments scr_*_vip is a constant upper LIMIT (e.g. 96%), while the
        # realized setpoint is in scr_*_sp. Detect constant-limit VIPs per team and switch to *_sp.
        raw = list(csv.DictReader(open(d / "GreenhouseClimate.csv", encoding="utf-8-sig")))
        def _is_limit(col: str) -> bool:
            xs = [_f(r.get(col)) for r in raw[::50]]
            xs = [x for x in xs if x is not None]
            if len(xs) < 10:
                return False
            m = sum(xs) / len(xs)
            return math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs)) < 6.0 and m > 75.0
        es_limit = _is_limit("scr_enrg_vip")
        bs_limit = _is_limit("scr_blck_vip")
        rows = []
        previous_temperature = None
        if True:
            for row in raw:
                tval = _f(row.get("%time"))
                if tval is None:
                    continue
                key = round(tval * 288.0)
                if key not in weather:
                    continue
                ta = _f(row.get("Tair"))
                rh = _f(row.get("Rhair"))
                if ta is None or rh is None or ta < 10.0 or ta > 38.0 or rh < 15.0 or rh > 100.0:
                    continue
                tick = key
                if _temperature_jump_limit_exceeded(previous_temperature, tick, ta):
                    continue
                previous_temperature = (tick, ta)
                t_out, rh_out, rad, par_out, wind, rain, pyr = weather[key]
                se = max(0.0, min(100.0, _f(row.get("EnScr"), 0.0))) / 100.0
                sb = max(0.0, min(100.0, _f(row.get("BlackScr"), 0.0))) / 100.0
                vl = max(0.0, min(100.0, _f(row.get("VentLee"), 0.0))) / 100.0
                vw = max(0.0, min(100.0, _f(row.get("Ventwind"), 0.0))) / 100.0
                # Official computed lamp PAR proxy (Tot_PAR_Lamps, max ~197), not an independent measurement.
                lamp_par = _f(row.get("Tot_PAR_Lamps"))
                if lamp_par is not None and lamp_par >= 0.0:
                    led = max(0.0, min(1.0, lamp_par / 197.0))
                else:
                    led = max(0.0, min(100.0, _f(row.get("AssimLight"), 0.0))) / 100.0
                vl_sp = _f(row.get("t_ventlee_vip"), 23.0)
                es_vip = _f(row.get("scr_enrg_vip"), se * 100.0)
                bs_vip = _f(row.get("scr_blck_vip"), sb * 100.0)
                es_sp = min(es_vip, _f(row.get("scr_enrg_sp"), es_vip)) if es_limit else es_vip
                bs_sp = min(bs_vip, _f(row.get("scr_blck_sp"), bs_vip)) if bs_limit else bs_vip
                dens = 4.5
                if stem_pts:
                    if not causal:
                        dens = stem_pts[0][1]
                    for tt, sd in stem_pts:
                        if tt <= tval:
                            dens = sd
                rows.append(StandardizedRow(
                    ts=f"d{tval:.3f}", t_air=ta, rh_air=rh, par_in=_f(row.get("Tot_PAR")), co2_air=_f(row.get("CO2air")),
                    pipe_low=_f(row.get("PipeLow"), 0.0), pipe_grow=_f(row.get("PipeGrow"), 0.0),
                    en_scr=se, blk_scr=sb, vent_lee=vl, vent_wind=vw, led=led,
                    hd_sp=_f(row.get("dx_vip"), 4.0), co2_dose=agc2_interval_dose(row.get("co2_dos")), density=dens,
                    t_out=t_out, rh_out=rh_out, rad=rad, par_out=par_out, wind=wind, rain=rain, heat_em=pyr,
                    heat_sp=_f(row.get("t_heat_vip"), 19.0), vent_lee_sp=vl_sp,
                    vent_wind_sp=_f(row.get("t_ventwind_vip"), vl_sp + 1.5),
                    min_lee_vent=_f(row.get("window_pos_lee_vip"), 0.0), min_pipe_temp=_f(row.get("t_rail_min_vip"), 0.0),
                    en_scr_sp=es_sp, blk_scr_sp=bs_sp,
                    led_sp=led * 100.0,
                ))
        out[d.name] = (fill_short_gaps(rows), y_act)
    return out


def _read_agc3_crop_info(crop_path: Path) -> tuple[float, dict[str, float], str | None]:
    wb = openpyxl.load_workbook(crop_path, read_only=True, data_only=True)
    # Final Harvest date (cell B1) & mean fresh weight [g/head]
    ws_h = wb["Final Harvest"]
    fws = []
    harvest_date: str | None = None
    for idx, r in enumerate(ws_h.iter_rows(values_only=True)):
        if idx == 0 and r and len(r) >= 2:
            if isinstance(r[1], datetime.datetime):
                harvest_date = r[1].strftime("%Y-%m-%d")
            elif isinstance(r[1], str) and len(r[1].strip()) >= 10:
                harvest_date = _norm_dt(r[1].strip())[:10] if _norm_dt(r[1].strip()) else r[1].strip()[:10]
        if r and len(r) >= 4 and isinstance(r[0], (int, float)):
            v = _f(r[3])
            if v is not None and v > 10.0:
                fws.append(v)
    mean_fw = sum(fws) / len(fws) if fws else 0.0

    # Daily plant density map
    dens_map = {}
    if "Plant Density" in wb.sheetnames:
        ws_d = wb["Plant Density"]
        for r in ws_d.iter_rows(values_only=True):
            if r and len(r) >= 2 and isinstance(r[0], datetime.datetime):
                dv = _f(r[1])
                if dv is not None and dv > 0:
                    dens_map[r[0].strftime("%Y-%m-%d")] = dv
    wb.close()
    return mean_fw, dens_map, harvest_date


def agc3_density_lookup(dens_map):
    """Use the latest published day even if that day's climate rows are missing.

    Start-of-day application is a replay convention for the day-resolution
    sheet. Do not fill earlier dates from a future density.
    """
    days = sorted(dens_map)
    def density_at(ts):
        i = bisect_right(days, ts[:10]) - 1
        return dens_map[days[i]] if i >= 0 else 25.0
    return density_at


def agc3_grid_time(value) -> str | None:
    """Resolve only sub-two-second export jitter around a native 5-minute tick."""
    dt = value
    if isinstance(value, str):
        try:
            dt = datetime.datetime.fromisoformat(value.strip())
        except ValueError:
            dt = None
            for fmt in ("%d-%m-%Y %H:%M:%S.%f", "%d-%m-%Y %H:%M:%S", "%d-%m-%Y %H:%M"):
                try:
                    dt = datetime.datetime.strptime(value.strip(), fmt)
                    break
                except ValueError:
                    continue
    if not isinstance(dt, datetime.datetime) or dt.tzinfo is not None:
        return None
    floor = dt.replace(minute=dt.minute - dt.minute % 5, second=0, microsecond=0)
    if dt - floor >= datetime.timedelta(seconds=150):
        floor += datetime.timedelta(minutes=5)
    if abs((dt - floor).total_seconds()) > 2.0:
        return None
    return floor.strftime("%Y-%m-%d %H:%M")


def agc3_grid_rows(rows: list[dict], *, align: bool, audit: dict | None = None) -> list[tuple[str, dict]]:
    if not align:
        return [(ts, r) for r in rows if (ts := _norm_dt(r.get("Date")))]
    result = {}
    conflicting = set()
    counts = {"raw": len(rows), "shifted_minute": 0, "off_grid": 0, "duplicates": 0, "conflicting_slots": 0}
    for row in rows:
        ts = agc3_grid_time(row.get("Date"))
        if ts is None:
            counts["off_grid"] += 1
            continue
        counts["shifted_minute"] += int(ts != _norm_dt(row["Date"]))
        values = {k: v for k, v in row.items() if k != "Date"}
        if ts in result:
            counts["duplicates"] += 1
            if result[ts] != values:
                conflicting.add(ts)
        else:
            result[ts] = values
    counts["conflicting_slots"] = len(conflicting)
    counts["retained"] = len(result) - len(conflicting)
    if audit is not None:
        audit.update(counts)
    return [(ts, result[ts]) for ts in sorted(result.keys() - conflicting)]


def agc3_logged_led_command(control: dict) -> float | None:
    """Normalized commanded lighting fraction; missing/invalid is not a measured zero."""
    vip = _f(control.get("assim_vip"))
    return vip / 100.0 if vip is not None and 0.0 <= vip <= 100.0 else None


def load_agc3(
    exp_root: Path, *, causal=False, led_input="legacy", lighting_audit: dict | None = None,
    align_clock=False, clock_audit: dict | None = None,
) -> dict[str, tuple[list[StandardizedRow], float]]:
    """Load AGC3 rows.

    logged_command gives an input independent of measured indoor PAR. It uses the
    recorded command, not verified electricity/irradiance; unknown commands assume
    off without looking at the target and are counted in lighting_audit. Legacy
    compatibility (including PAR-derived lamp estimates) remains the default.
    align_clock optionally repairs timestamp export jitter, drops conflicting
    duplicate slots and keeps a per-workbook counts ledger in clock_audit.
    """
    if led_input not in ("legacy", "logged_command"):
        raise ValueError(f"Unknown AGC3 lighting input policy: {led_input}")
    wpath = exp_root / "Weather.xlsx"
    if not wpath.exists():
        wpath = exp_root.parent / "Weather.xlsx"
    weather = {}
    wa = clock_audit.setdefault("weather", {}) if clock_audit is not None else None
    for ts, row in agc3_grid_rows(_read_xlsx_dicts(wpath), align=align_clock, audit=wa):
        t_out = _f(row.get("Tout"))
        rh_out = _f(row.get("Rhout"))
        rad = _f(row.get("Iglob"), 0.0)
        par_out = _f(row.get("PARout"), rad * 2.05)
        wind = _f(row.get("Windsp"), 2.0)
        rain = _f(row.get("Rain"), 0.0)
        pyr = _f(row.get("Pyrgeo"), -25.0)
        if t_out is not None and rh_out is not None:
            weather[ts] = (t_out, max(10.0, min(100.0, rh_out)), max(0.0, rad), max(0.0, par_out), max(0.1, wind), 1.0 if rain > 0.1 else 0.0, max(-120.0, min(10.0, pyr)))

    out = {}
    for d in sorted(exp_root.iterdir()):
        if not d.is_dir() or not (d / "GreenhouseClimate.xlsx").exists():
            continue
        y_act, dens_map, harvest_date = _read_agc3_crop_info(d / "GreenhouseCrop.xlsx")
        density_at = agc3_density_lookup(dens_map)
        ctrl_map = {}
        has_active_assim_vip = False
        light_counts = {"known_commands": 0, "unknown_commands": 0, "positive_commands": 0}
        ca = clock_audit.setdefault(d.name, {}) if clock_audit is not None else None
        if (d / "GreenhouseControls.xlsx").exists():
            for ts, crow in agc3_grid_rows(_read_xlsx_dicts(d / "GreenhouseControls.xlsx"), align=align_clock,
                                          audit=ca.setdefault("controls", {}) if ca is not None else None):
                ctrl_map[ts] = crow
                if not causal and (_f(crow.get("assim_vip"), 0.0) or 0.0) > 5.0:
                    has_active_assim_vip = True
        rows = []
        previous_temperature = None
        for ts, row in agc3_grid_rows(_read_xlsx_dicts(d / "GreenhouseClimate.xlsx"), align=align_clock,
                                      audit=ca.setdefault("climate", {}) if ca is not None else None):
            if ts not in weather:
                continue
            if harvest_date and ts[:10] > harvest_date:
                break
            ta = _f(row.get("Tair"))
            rh = _f(row.get("Rhair"))
            if ta is None or rh is None or ta < 8.0 or ta > 38.0 or rh < 15.0 or rh > 100.0:
                continue
            tick = slot(ts)
            if _temperature_jump_limit_exceeded(previous_temperature, tick, ta):
                continue
            previous_temperature = (tick, ta)
            t_out, rh_out, rad, par_out, wind, rain, pyr = weather[ts]
            se = max(0.0, min(100.0, _f(row.get("EnScr"), 0.0))) / 100.0
            sb = max(0.0, min(100.0, _f(row.get("BlckScr"), 0.0))) / 100.0
            vl = max(0.0, min(100.0, _f(row.get("VentLee"), 0.0))) / 100.0
            vw = max(0.0, min(100.0, _f(row.get("VentWind"), 0.0))) / 100.0
            crow = ctrl_map.get(ts, {})
            # Prioritize official PARin sensor over sparse/noisy PARin_sigrow
            par_in_val = _f(row.get("PARin"))
            if par_in_val is None or par_in_val < 0.0:
                par_in_val = _f(row.get("PARin_sigrow"))
            # AGC #3 AssimLight column is stuck at 100% during dark hours in 5/6 compartments!
            # Use assim_vip when logged (95-99.8% night PAR agreement), and cross-check night PARin.
            logged_led = agc3_logged_led_command(crow)
            if logged_led is None:
                light_counts["unknown_commands"] += 1
            else:
                light_counts["known_commands"] += 1
                light_counts["positive_commands"] += int(logged_led > 0)
            vip_led_pct = max(0.0, min(100.0, _f(crow.get("assim_vip"), 0.0) or 0.0))
            if causal and vip_led_pct > 5.0:
                has_active_assim_vip = True
            if led_input == "logged_command":
                led = logged_led if logged_led is not None else 0.0
            elif rad < 5.0 and par_in_val is not None:
                # At night (zero solar), PARin directly measures true LED output (270 umol/m2/s max)
                led = max(0.0, min(1.0, par_in_val / 270.0)) if par_in_val > 10.0 else 0.0
            elif has_active_assim_vip:
                led = vip_led_pct / 100.0
            else:
                # Fallback for teams without assim_vip (e.g. Exp1 reference): infer daytime LED from excess PARin
                if par_in_val is not None:
                    tau_est = (1.0 - 0.35 * se) * (1.0 - 0.55 * sb)
                    excess_par = par_in_val - par_out * 0.52 * tau_est
                    led = max(0.0, min(1.0, excess_par / 270.0)) if excess_par > 35.0 else 0.0
                else:
                    led = 0.0
            vl_sp = _f(crow.get("vent_templee_vip"), 22.0)
            rows.append(StandardizedRow(
                ts=ts, t_air=ta, rh_air=rh, par_in=par_in_val, co2_air=_f(row.get("CO2air")),
                pipe_low=_f(row.get("Tpipe"), 0.0), pipe_grow=0.0,
                en_scr=se, blk_scr=sb, vent_lee=vl, vent_wind=vw, led=led,
                hd_sp=_f(crow.get("dx_vip"), 4.0), co2_dose=0.0, density=density_at(ts),
                t_out=t_out, rh_out=rh_out, rad=rad, par_out=par_out, wind=wind, rain=rain, heat_em=pyr,
                heat_sp=_f(crow.get("heating_temp_vip"), 16.0), vent_lee_sp=vl_sp,
                vent_wind_sp=_f(crow.get("vent_tempwind_vip"), vl_sp + 1.5),
                min_lee_vent=_f(crow.get("lee_wind_min_vip"), 0.0), min_pipe_temp=_f(crow.get("net_pipe_vip"), 0.0),
                en_scr_sp=_f(crow.get("scr_enrg_vip"), se * 100.0), blk_scr_sp=_f(crow.get("scr_blck_vip"), sb * 100.0),
                led_sp=led * 100.0 if led_input == "logged_command" else (
                    vip_led_pct if has_active_assim_vip else led * 100.0
                ),
            ))
        if lighting_audit is not None:
            lighting_audit[d.name] = light_counts
        filled = fill_short_gaps(rows)
        # The crop management sheet is independent of weather/indoor imputation.
        out[d.name] = ([replace(r, density=density_at(r.ts)) if r.imputed else r for r in filled], y_act)
    return out


def load_agc4() -> dict[str, tuple[list[StandardizedRow], float]]:
    w4 = load_agc4_weather()
    out = {}
    for tid, _lbl, _col in AGC4_TEAMS:
        raw = load_agc4_raw(tid, w4)
        rows = [
            StandardizedRow(
                ts=r[0], t_air=r[1], rh_air=r[2], par_in=r[3], co2_air=r[4],
                pipe_low=r[5], pipe_grow=0.0, en_scr=r[6], blk_scr=r[7],
                vent_lee=r[8], vent_wind=r[9], led=r[10], hd_sp=r[11], co2_dose=r[12],
                density=r[15], t_out=r[16], rh_out=r[17], rad=r[18], par_out=r[19],
                wind=r[20], rain=r[21], heat_em=r[22],
                heat_sp=r[23], vent_lee_sp=r[24], vent_wind_sp=r[25],
                min_lee_vent=r[26], min_pipe_temp=r[27], en_scr_sp=r[28], blk_scr_sp=r[29], led_sp=r[30],
            )
            for r in raw
        ]
        out[tid] = (rows, float(AGC4_HARVEST[tid]["red_fw_pot"]))
    return out


def calibrate_crop_only_on_reference(
    crop_name: str,
    hw_key: str,
    ref_rows: list[StandardizedRow],
    ref_yield_act: float,
    params: MicroclimateParams,
) -> tuple[float, float]:
    """Calibrate ONLY 2 crop physiological scalars (k_tr, k_yield) on Reference while keeping microclimate FIXED."""
    hw = EDITION_HARDWARE_SPECS[hw_key]
    best_ktr, best_rh = 1.5, 999.0
    for k_tr in [0.6, 0.9, 1.2, 1.5, 1.8, 2.2, 2.6, 3.0, 3.5]:
        crop = create_crop_model(crop_name, k_tr=k_tr)
        res = UniversalMicroclimateSimulator(hw, crop, params).run(ref_rows, closed_loop=False)
        if res["rh_rmse"] < best_rh:
            best_rh = res["rh_rmse"]
            best_ktr = k_tr

    # Fine-tune k_tr around best
    for delta in [-0.2, -0.1, 0.1, 0.2]:
        cand = max(0.3, best_ktr + delta)
        crop = create_crop_model(crop_name, k_tr=cand)
        res = UniversalMicroclimateSimulator(hw, crop, params).run(ref_rows, closed_loop=False)
        if res["rh_rmse"] < best_rh:
            best_rh = res["rh_rmse"]
            best_ktr = cand

    # Calibrate k_yield via 1D bisection on Reference ONLY (handles exponential LAI feedback like Lettuce cleanly!)
    lo, hi = 0.002, 0.25
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        crop_m = create_crop_model(crop_name, k_tr=best_ktr, k_yield=mid)
        res_m = UniversalMicroclimateSimulator(hw, crop_m, params).run(ref_rows, closed_loop=False)
        if res_m["yield_sim"] < ref_yield_act:
            lo = mid
        else:
            hi = mid
    k_yield = 0.5 * (lo + hi)
    return round(best_ktr, 3), round(k_yield, 5)


def main():
    params = MicroclimateParams()  # 100% FROZEN Venlo core from AGC #4 Reference!
    datasets = [
        ("AGC #1 (2018 Cucumber)", "agc1_cucumber", "cucumber", "Reference(Growers)", load_agc1(), False),
        ("AGC #2 (2019-20 Cherry Tomato)", "agc2_cherry_tomato", "cherry_tomato", "Reference", load_agc2(), True),
        ("AGC #3 Exp1 (2022 Lettuce Winter)", "agc3_lettuce", "lettuce", "reference",
         load_agc3(ROOT / "agc_editions_1_2_3" / "agc3_2022" / "1st Experiment" / "1st Experiment" / "TimeSeries_1stExperiment"), True),
        ("AGC #3 Exp2 (2022 Lettuce Summer)", "agc3_lettuce", "lettuce", "reference",
         load_agc3(ROOT / "agc_editions_1_2_3" / "agc3_2022" / "2nd Experiment" / "2nd Experiment" / "TimeSeries"), True),
        ("AGC #4 (2024 Dwarf Tomato)", "agc4_dwarf_tomato", "dwarf_tomato", "reference", load_agc4(), True),
    ]

    summary = {"microclimate_params": params.__dict__, "editions": {}}

    # Calibrate each crop species ONCE on its first Reference compartment (Lettuce calibrated on Exp1 Reference ONLY, Exp2 uses transferred parameters.)
    calibrated_crops: dict[str, tuple[float, float]] = {}

    for title, hw_key, crop_name, ref_key, teams_data, has_vip in datasets:
        hw = EDITION_HARDWARE_SPECS[hw_key]
        if crop_name not in calibrated_crops:
            ref_rows, ref_y = teams_data[ref_key]
            calibrated_crops[crop_name] = calibrate_crop_only_on_reference(crop_name, hw_key, ref_rows, ref_y, params)
        k_tr, k_yield = calibrated_crops[crop_name]

        print(f"\n=== {title} | Hardware={hw_key} | Crop={crop_name} (k_tr={k_tr}, k_yield={k_yield}) ===")
        ed_res = {"crop": crop_name, "k_tr": k_tr, "k_yield": k_yield, "teams": {}}
        eval_t_dec, eval_t_cl, eval_rh, eval_par, eval_yerr = [], [], [], [], []

        for tname, (rows, y_act) in teams_data.items():
            sim_dec = UniversalMicroclimateSimulator(hw, create_crop_model(crop_name, k_tr=k_tr, k_yield=k_yield), params)
            r_dec = sim_dec.run(rows, closed_loop=False)
            r_cl = None
            if has_vip:
                sim_cl = UniversalMicroclimateSimulator(hw, create_crop_model(crop_name, k_tr=k_tr, k_yield=k_yield), params)
                r_cl = sim_cl.run(rows, closed_loop=True)

            y_err_pct = abs(r_dec["yield_sim"] - y_act) / max(1e-6, y_act) * 100.0 if y_act > 0 else float("nan")
            is_ref = (tname == ref_key) and ("Exp2" not in title)
            tag = "REF" if is_ref else "EVAL"
            cl_str = f"| CL: T={r_cl['t_rmse']:.2f}C RH={r_cl['rh_rmse']:.1f}pp VL={r_cl['vl_rmse']:.1f}%" if r_cl else ""
            par_str = f"PAR={r_dec['par_rmse']:.1f}" if not math.isnan(r_dec["par_rmse"]) else "PAR=  —"
            print(
                f"  [{tag:5s}] {tname:18s} ({r_dec['days']:5.1f}d) | Dec: T={r_dec['t_rmse']:.2f}C (bias {r_dec['t_bias']:+.2f}) "
                f"RH={r_dec['rh_rmse']:.1f}pp {par_str:9s} {cl_str} | Yield: {r_dec['yield_sim']:.1f}/{y_act:.1f} {r_dec['yield_unit']} ({y_err_pct:.1f}%)"
            )
            if not is_ref:
                eval_t_dec.append(r_dec["t_rmse"])
                eval_rh.append(r_dec["rh_rmse"])
                if not math.isnan(r_dec["par_rmse"]):
                    eval_par.append(r_dec["par_rmse"])
                if not math.isnan(y_err_pct):
                    eval_yerr.append(y_err_pct)
                if r_cl:
                    eval_t_cl.append(r_cl["t_rmse"])
            ed_res["teams"][tname] = {"decoupled": r_dec, "closed_loop": r_cl, "yield_act": round(y_act, 2), "yield_err_pct": round(y_err_pct, 1)}

        avg_dec = sum(eval_t_dec) / len(eval_t_dec)
        avg_rh = sum(eval_rh) / len(eval_rh)
        avg_y = sum(eval_yerr) / len(eval_yerr)
        avg_cl = sum(eval_t_cl) / len(eval_t_cl) if eval_t_cl else float("nan")
        print(f"  --> EVAL MEAN: Dec T={avg_dec:.2f}C | CL T={avg_cl:.2f}C | RH={avg_rh:.1f}pp | Yield MAPE={avg_y:.1f}%")
        summary["editions"][title] = ed_res

    out_path = ROOT / "outputs" / "four_editions_benchmark.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved full benchmark to {out_path}")


if __name__ == "__main__":
    main()
