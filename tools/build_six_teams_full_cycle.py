"""Generate full-cycle (Sept-Nov 2024) synchronized 6-compartment dataset for six_compartments.html.

Upgraded physics grounded in Maree et al. (Sensors 2025, 25, 4321):
1. Decoupled solar thermal gain (~0.50-0.65) vs fixed-height 0.5m PAR sensor shading
   (as dwarf tomato canopy grows up to ~0.40m + 0.13m pot, leaves shade the table PAR sensor).
2. Two-zone screen airflow suppression: when the transparent LUXOUS energy screen is 95% closed,
   roof vents exchange air primarily above the screen, suppressing crop-zone ventilation by ~78%.
3. Sky longwave radiative cooling (`weather/heat_emission`, pyrgeometer W/m2), blocked by screens.
4. Adjacent heated compartments & corridor wall buffer (~20.5-21.0 C, Fig. 1 & Fig. A1).
5. Pipe thermal inertia (~25 min decay when circulation pump stops and sensor reads 0 C, Table A2).
6. Official fogging deadzone = 2.5 g/m3 above Humidity Deficit setpoint (Table A1).
7. Forward-filled real per-team plant density schedule (56 -> 42 -> 30 -> 20 pots/m2).
"""

from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from greenhouse_digital_twin.control.iisi_climate_computer import (
    HoogendoornIISIComputer,
    IISISetpoints,
)
from greenhouse_digital_twin.physics.agc_time import coverage, slot
from greenhouse_digital_twin.physics.universal_microclimate import solve_cover_node

DATA_DIR = ROOT / "autonomous_greenhouse_challenge4_timeseries" / "timeseries"
OUT_JSON = ROOT / "docs" / "site" / "vendor" / "six_teams_full_cycle.json"

TEAMS = [
    ("agrifusion", "Agrifusion", "#0284c7"),
    ("ideas", "IDEAS", "#14805a"),
    ("mugrow", "MuGrow", "#9333ea"),
    ("reference", "Reference (对照)", "#475569"),
    ("tomatonuts", "Tomatonuts", "#ea580c"),
    ("trigger", "Trigger", "#ca8a04"),
]

OFFICIAL_HARVEST = {
    "ideas":      {"red_fw_pot": 219, "dmp": 6.8, "avg_dens": 39.7, "profit_m2_day": 0.34, "days": 70},
    "mugrow":     {"red_fw_pot": 252, "dmp": 7.3, "avg_dens": 33.1, "profit_m2_day": 0.18, "days": 70},
    "trigger":    {"red_fw_pot": 268, "dmp": 5.9, "avg_dens": 33.4, "profit_m2_day": 0.13, "days": 80},
    "reference":  {"red_fw_pot": 275, "dmp": 6.6, "avg_dens": 25.3, "profit_m2_day": 0.13, "days": 74},
    "agrifusion": {"red_fw_pot": 258, "dmp": 7.2, "avg_dens": 25.0, "profit_m2_day": 0.12, "days": 78},
    "tomatonuts": {"red_fw_pot": 283, "dmp": 6.0, "avg_dens": 23.0, "profit_m2_day": 0.04, "days": 80},
}


def _f(v, default=None):
    try:
        x = float(v)
        return x if math.isfinite(x) else default
    except (TypeError, ValueError):
        return default


def _esat(t_c: float) -> float:
    return 610.78 * math.exp(17.2694 * t_c / (t_c + 237.3))


def _abs_hum(t_c: float, rh_pct: float) -> float:
    return (_esat(t_c) * rh_pct / 100.0) * 2.16679 / (t_c + 273.15)


def _rh_from_ah(t_c: float, ah: float) -> float:
    ah_sat = _esat(t_c) * 2.16679 / (t_c + 273.15)
    return max(5.0, min(100.0, 100.0 * ah / max(1e-6, ah_sat)))


def load_weather() -> dict[str, tuple[float, float, float, float, float, float, float]]:
    weather = {}
    with open(DATA_DIR / "weather.csv", "r", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            ts = row["time"][:16]
            t_out = _f(row.get("weather/air_temperature.outside"))
            rh_out = _f(row.get("weather/relative_humidity.outside"))
            rad = _f(row.get("weather/radiation_global"), 0.0)
            par_out = _f(row.get("weather/par.outside"), rad * 2.05)
            wind = _f(row.get("weather/wind_speed"), 2.0)
            rain = _f(row.get("weather/rain_state"), 0.0)
            heat_em = _f(row.get("weather/heat_emission"), -25.0)  # negative W/m2 sky cooling
            if t_out is not None and rh_out is not None:
                weather[ts] = (
                    t_out,
                    max(10.0, min(100.0, rh_out)),
                    max(0.0, rad),
                    max(0.0, par_out),
                    max(0.1, wind),
                    1.0 if rain > 0.1 else 0.0,
                    max(-120.0, min(10.0, heat_em)),
                )
    return weather


def load_team(name: str, weather: dict) -> list[tuple]:
    rows = []
    last_dens = 56.0
    prev_ta = None
    with open(DATA_DIR / f"{name}.csv", "r", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            d_raw = _f(row.get("dwarf_tomato/plant_density"), None)
            if d_raw is not None and d_raw > 0:
                last_dens = d_raw
            ts = row["time"][:16]
            if ts not in weather:
                continue
            ta = _f(row.get("compartment/air_temperature"))
            rh = _f(row.get("compartment/relative_humidity"))
            if ta is None or rh is None or ta < 10.0 or ta > 36.0 or rh < 15.0 or rh > 100.0:
                continue
            # Filter isolated single-step sensor glitch spikes (>6 C jump in 5 min)
            if prev_ta is not None and abs(ta - prev_ta) > 6.0:
                continue
            prev_ta = ta
            par = _f(row.get("compartment/par"))
            co2 = _f(row.get("compartment/co2_concentration"))
            tp = _f(row.get("compartment/heating_lower_circuit/pipe_temperature"), 0.0)
            se = max(0.0, min(100.0, _f(row.get("compartment/screen_energy/screen_position"), 0.0))) / 100.0
            sb = max(0.0, min(100.0, _f(row.get("compartment/screen_blackout/screen_position"), 0.0))) / 100.0
            vl = max(0.0, min(100.0, _f(row.get("compartment/window_position_lee_side"), 0.0))) / 100.0
            vw = max(0.0, min(100.0, _f(row.get("compartment/window_position_wind_side"), 0.0))) / 100.0
            led = max(0.0, min(100.0, _f(row.get("compartment/lamps_activation_percentage"), 0.0))) / 100.0
            hd_sp = _f(row.get("compartment/humidity_deficit_vip"), 5.0)
            co2_dose = max(0.0, _f(row.get("energy/co2_dosage"), 0.0))
            eh_mj = max(0.0, _f(row.get("energy/energy_use.heating"), 0.0))
            el_kwh = max(0.0, _f(row.get("energy/electricity_use.lighting"), 0.0))
            h_sp = _f(row.get("compartment/heating_temperature_vip"), 19.0)
            vl_sp = _f(row.get("compartment/ventilation_temperature_lee_side_vip"), 23.0)
            vw_sp = _f(row.get("compartment/ventilation_temperature_wind_side_vip"), vl_sp + 1.5)
            min_vl = _f(row.get("compartment/minimum_window_position_lee_side_vip"), 0.0)
            min_tp = _f(row.get("compartment/minimum_pipe_temperature_vip"), 0.0)
            es_sp = _f(row.get("compartment/screen_energy/screen_position_vip"), se * 100.0)
            bs_sp = _f(row.get("compartment/screen_blackout/screen_position_vip"), sb * 100.0)
            led_sp = _f(row.get("compartment/lamps_activation_percentage_setpoint"), led * 100.0)
            t_out, rh_out, rad, par_out, wind, rain, heat_em = weather[ts]
            rows.append(
                (ts, ta, rh, par, co2, tp, se, sb, vl, vw, led, hd_sp, co2_dose, eh_mj, el_kwh, last_dens,
                 t_out, rh_out, rad, par_out, wind, rain, heat_em, h_sp, vl_sp, vw_sp, min_vl, min_tp, es_sp, bs_sp, led_sp)
            )
    return rows


def simulate_team(rows: list[tuple], params: list[float], record_hourly: bool = False):
    (cap_th, u_cov, k_vent, tau_sol, k_tr, k_fog, k_pipe, k_led_h,
     k_par_sol, k_par_shade, k_co2_v, u_adj, t_adj, h_mass, cap_mass, k_sky) = params

    T = rows[0][1]
    T_mass = T
    T_pipe_eff = T
    ah = _abs_hum(T, rows[0][2])
    co2 = rows[0][4] if (rows[0][4] is not None and 250 <= rows[0][4] <= 1800) else 450.0
    dt = 300.0
    h_mean = 4.2

    se_t = se_rh = se_par = se_co2 = 0.0
    n_t = n_par = n_co2 = 0

    cum_heat_act = 0.0
    cum_heat_sim = 0.0
    cum_led_act = 0.0
    cum_led_sim = 0.0
    gdd = 0.0
    fruit_dm_g_pot = 0.0

    hourly = []
    iisi = HoogendoornIISIComputer()
    iisi.state.lee_vent_pct = rows[0][8] * 100.0
    iisi.state.wind_vent_pct = rows[0][9] * 100.0
    iisi.state.pipe_temp_c = rows[0][5]
    iisi.state.pump_on = rows[0][5] > 15.0

    for i, r in enumerate(rows):
        (ts, ta_m, rh_m, par_m, co2_m, tp, se, sb, vl, vw, led, hd_sp,
         co2_dose, eh_mj, el_kwh, dens, t_out, rh_out, rad, par_out, wind, rain, heat_em,
         h_sp, vl_sp, vw_sp, min_vl, min_tp, es_sp, bs_sp, led_sp) = r

        if record_hourly:
            iisi_act = iisi.step(
                t_air_c=ta_m, rh_pct=rh_m, co2_ppm=co2_m if co2_m is not None else 500.0,
                t_out_c=t_out, wind_m_s=wind, is_raining=rain > 0.5, global_rad_w_m2=rad,
                setpoints=IISISetpoints(
                    heating_temp_c=h_sp, vent_lee_temp_c=vl_sp, vent_wind_temp_c=vw_sp,
                    min_lee_vent_pct=min_vl, min_pipe_temp_c=min_tp, hd_setpoint_gm3=hd_sp,
                    energy_screen_pct=es_sp, blackout_screen_pct=bs_sp, led_pct=led_sp,
                ),
                dt_s=300.0,
            )
        else:
            iisi_act = None

        day_frac = min(1.0, (slot(ts) - slot(rows[0][0])) / (288.0 * 48.0))
        lai = (0.35 + 2.45 * (day_frac ** 0.75)) * ((dens / 42.0) ** 0.45)

        # Optical transmittance: LUXOUS energy screen (~15% shade), OBSCURA blackout (~96% shade)
        # Verified Ludvig Svensson datasheet: LUXOUS 1547 D FR (24% diffuse -> 15% direct, 47% energy)
        # & OBSCURA 9950 FR W (99% PAR blocking, 50% energy)
        f_dir = max(0.0, min(1.0, rad / 400.0))
        es_shade = 0.24 - 0.09 * f_dir
        tau_opt = (1.0 - es_shade * se) * (1.0 - 0.99 * sb)
        # Fixed-height 0.5m PAR sensor experiences mild canopy shading as plants reach ~0.4m height
        sensor_shade = 1.0 - k_par_shade * (day_frac ** 1.1) * ((dens / 42.0) ** 0.3)
        par_sim = par_out * k_par_sol * tau_opt * max(0.55, sensor_shade) + led * 196.5

        v_eff = 0.65 * vl + 0.35 * vw
        # Strong two-zone screen suppression of roof ventilation reaching the crop zone
        screen_vent_block = (1.0 - 0.76 * se) * (1.0 - 0.80 * sb)
        g_vent = 0.00050 + k_vent * v_eff * (0.45 + 0.35 * wind) * screen_vent_block

        # Cover heat transfer reduced strongly by dual screens
        u_eff = u_cov * (1.0 - 0.47 * se) * (1.0 - 0.50 * sb)

        # Pipe thermal inertia (~25 min decay when pump stops and sensor reports 0 C)
        if tp > 15.0:
            T_pipe_eff = tp
        else:
            T_pipe_eff = T + (T_pipe_eff - T) * math.exp(-dt / 1500.0)
        q_pipe = k_pipe * max(0.0, T_pipe_eff - T)

        # LED heat (62.5 W/m2 max electrical) + true solar thermal gain (independent of 0.5m PAR sensor)
        q_led = led * 62.5 * k_led_h
        q_sol = rad * tau_sol * tau_opt

        # Sky longwave cooling (heat_em <= 0), blocked by closed screens
        q_sky = k_sky * heat_em * (1.0 - 0.65 * se) * (1.0 - 0.75 * sb)

        ah_sat = _abs_hum(T, 100.0)
        hd = max(0.0, ah_sat - ah)
        m_tr = k_tr * lai * (0.00075 * hd + 0.000016 * par_sim)

        # Official Table A1 fogging deadzone = 2.5 g/m3
        m_fog = 0.0
        if hd_sp is not None and hd_sp > 0.5 and hd > hd_sp + 2.5:
            m_fog = min(0.0611, k_fog * (hd - (hd_sp + 2.5)))
        q_lat = 2450.0 * (m_tr + m_fog)

        # White-box Lewis Cover Node (synced with universal_microclimate.py)
        u_scale_eff = 1.28 * (u_cov / 3.875)
        q_cov, m_cond, t_cov, _t_sky = solve_cover_node(
            T, ah, t_out, rh_out, wind, heat_em, se, sb, u_scale_eff
        )
        u_lin = q_cov / (T - t_cov) if abs(T - t_cov) > 0.1 else 2.5 * u_scale_eff
        u_lin = max(0.3, min(15.0, u_lin))

        # 2-node thermal balance + adjacent heated compartment/corridor coupling
        g_th = u_lin + 1200.0 * g_vent + u_adj + h_mass
        q_in = q_sol * 0.72 + q_pipe + q_led - q_lat
        T_eq = (
            u_lin * t_cov
            + 1200.0 * g_vent * t_out
            + u_adj * t_adj
            + h_mass * T_mass
            + q_in
        ) / max(1.0, g_th)
        alpha_t = 1.0 - math.exp(-g_th * dt / cap_th)
        T = T + alpha_t * (T_eq - T)

        q_mass = q_sol * 0.28 + h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)
        T_mass = T_mass + (q_mass * dt) / cap_mass

        # Moisture balance with Lewis roof condensation sink
        ah_out = _abs_hum(t_out, rh_out)
        ah_eq = ah_out + (m_tr + m_fog - m_cond) / max(1e-4, g_vent)
        alpha_h = 1.0 - math.exp(-g_vent * dt / h_mean)
        ah = max(1.0, ah + alpha_h * (ah_eq - ah))
        rh_sim = _rh_from_ah(T, ah)

        # CO2 balance
        co2_in = (co2_dose * 1000.0 / dt) * 545.0
        co2_upt = 0.00010 * lai * par_sim / (par_sim + 260.0) * 545.0
        g_c = max(0.00045, g_vent * k_co2_v)
        co2_eq = 420.0 + (co2_in - co2_upt) / g_c
        alpha_c = 1.0 - math.exp(-g_c * dt / h_mean)
        co2 = max(280.0, min(1500.0, co2 + alpha_c * (co2_eq - co2)))

        # Cumulative energy
        cum_heat_act += eh_mj / 3.6
        cum_heat_sim += (2.0 * max(0.0, tp - T) if tp > 15.0 else 0.0) * dt / 3.6e6
        cum_led_act += el_kwh
        cum_led_sim += (led * 62.5) * dt / 3.6e6

        # Dwarf tomato fruit accumulation (canopy-top PAR, Michaelis-Menten light saturation,
        # CO2 limitation, 3D sub-linear density crowding, and GDD-driven red fruit ripening)
        par_canopy = par_out * 0.48 * tau_opt + led * 196.5
        lai_crop = (0.40 + 2.8 * (day_frac ** 0.72)) * ((dens / 36.0) ** 0.55)
        light_int = 1.0 - math.exp(-0.72 * lai_crop)
        f_light = (par_canopy * light_int) / (par_canopy * light_int + 180.0)
        f_co2 = co2 / (co2 + 420.0)
        f_temp = max(0.20, 1.0 - ((T - 21.5) / 12.0) ** 2)
        gdd += max(0.0, T - 10.0) * (dt / 86400.0)
        if gdd > 165.0:
            fruit_dm_g_pot += (0.062 * f_light * f_co2 * f_temp * (dt / 3600.0)) / ((max(14.0, dens) / 30.0) ** 0.55)

        se_t += (T - ta_m) ** 2
        se_rh += (rh_sim - rh_m) ** 2
        n_t += 1
        if par_m is not None:
            se_par += (par_sim - par_m) ** 2
            n_par += 1
        if co2_m is not None and 250 <= co2_m <= 1800:
            se_co2 += (co2 - co2_m) ** 2
            n_co2 += 1

        if record_hourly and ((slot(ts) - slot(rows[0][0])) % 12 == 0 or i == len(rows) - 1):
            ripen_frac = max(0.0, min(0.96, 1.0 / (1.0 + math.exp(-(gdd - 620.0) / 65.0))))
            fw_total_pot = fruit_dm_g_pot / 0.068
            fw_pot = fw_total_pot * ripen_frac
            yield_kg_m2 = (fw_total_pot * dens) / 1000.0
            hourly.append({
                "ts": ts,
                "t_act": round(ta_m, 2),
                "t_sim": round(T, 2),
                "t_out": round(t_out, 2),
                "rh_act": round(rh_m, 1),
                "rh_sim": round(rh_sim, 1),
                "rh_out": round(rh_out, 1),
                "par_act": round(par_m, 1) if par_m is not None else 0.0,
                "par_sim": round(par_sim, 1),
                "par_out": round(par_out, 1),
                "co2_act": round(co2_m, 0) if co2_m is not None else 420.0,
                "co2_sim": round(co2, 0),
                "dens": round(dens, 0),
                "vent": round(v_eff * 100.0, 0),
                "vl_act": round(vl * 100.0, 1),
                "vl_sim": round(iisi_act.lee_vent_pct, 1) if iisi_act else 0.0,
                "tp_sim": round(iisi_act.pipe_temp_c, 1) if iisi_act else 0.0,
                "se": round(se * 100.0, 0),
                "se_sim": round(iisi_act.energy_screen_pct, 1) if iisi_act else 0.0,
                "sb": round(sb * 100.0, 0),
                "sb_sim": round(iisi_act.blackout_screen_pct, 1) if iisi_act else 0.0,
                "led": round(led * 100.0, 0),
                "pipe": round(tp, 1),
                "rain": int(rain),
                "heat_act": round(cum_heat_act, 2),
                "heat_sim": round(cum_heat_sim, 2),
                "led_act": round(cum_led_act, 2),
                "led_sim": round(cum_led_sim, 2),
                "yield_m2": round(yield_kg_m2, 2),
                "fw_pot": round(fw_pot, 1),
            })

    rmse = {
        "t": round(math.sqrt(se_t / max(1, n_t)), 2),
        "rh": round(math.sqrt(se_rh / max(1, n_t)), 2),
        "par": round(math.sqrt(se_par / max(1, n_par)), 1),
        "co2": round(math.sqrt(se_co2 / max(1, n_co2)), 1),
    }
    return rmse, hourly


def simulate_team_closed_loop(rows: list[tuple], params: list[float]):
    """Conditional replay with recorded weather, dosage, density and setpoints."""
    (cap_th, u_cov, k_vent, tau_sol, k_tr, k_fog, k_pipe, k_led_h,
     k_par_sol, k_par_shade, k_co2_v, u_adj, t_adj, h_mass, cap_mass, k_sky) = params

    T = rows[0][1]
    T_mass = T
    T_pipe_eff = T
    ah = _abs_hum(T, rows[0][2])
    co2 = rows[0][4] if (rows[0][4] is not None and 250 <= rows[0][4] <= 1800) else 450.0
    dt = 300.0
    h_mean = 4.2

    iisi = HoogendoornIISIComputer()
    iisi.state.lee_vent_pct = rows[0][8] * 100.0
    iisi.state.wind_vent_pct = rows[0][9] * 100.0
    iisi.state.pipe_temp_c = rows[0][5]
    iisi.state.pump_on = rows[0][5] > 15.0
    iisi.state.energy_screen_pct = rows[0][6] * 100.0
    iisi.state.blackout_screen_pct = rows[0][7] * 100.0

    se_t = se_rh = se_par = se_co2 = se_vl = se_tp = se_es = se_bs = 0.0
    n_t = n_par = n_co2 = 0
    cum_heat_cl = 0.0
    cum_led_cl = 0.0
    gdd_cl = 0.0
    fruit_dm_cl = 0.0
    hourly_cl = []

    for i, r in enumerate(rows):
        (ts, ta_m, rh_m, par_m, co2_m, tp_m, se_m, sb_m, vl_m, vw_m, led_m, hd_sp,
         co2_dose, eh_mj, el_kwh, dens, t_out, rh_out, rad, par_out, wind, rain, heat_em,
         h_sp, vl_sp, vw_sp, min_vl, min_tp, es_sp, bs_sp, led_sp) = r

        rh_cur = _rh_from_ah(T, ah)
        act = iisi.step(
            t_air_c=T, rh_pct=rh_cur, co2_ppm=co2,
            t_out_c=t_out, wind_m_s=wind, is_raining=rain > 0.5, global_rad_w_m2=rad,
            setpoints=IISISetpoints(
                heating_temp_c=h_sp, vent_lee_temp_c=vl_sp, vent_wind_temp_c=vw_sp,
                min_lee_vent_pct=min_vl, min_pipe_temp_c=min_tp, hd_setpoint_gm3=hd_sp,
                energy_screen_pct=es_sp, blackout_screen_pct=bs_sp, led_pct=led_sp,
            ),
            dt_s=300.0,
        )
        se = act.energy_screen_pct / 100.0
        sb = act.blackout_screen_pct / 100.0
        vl = act.lee_vent_pct / 100.0
        vw = act.wind_vent_pct / 100.0
        led = act.led_pct / 100.0
        tp = act.pipe_temp_c

        day_frac = min(1.0, (slot(ts) - slot(rows[0][0])) / (288.0 * 48.0))
        lai = (0.35 + 2.45 * (day_frac ** 0.75)) * ((dens / 42.0) ** 0.45)
        # Verified Ludvig Svensson datasheet: LUXOUS 1547 D FR (24% diffuse -> 15% direct, 47% energy)
        # & OBSCURA 9950 FR W (99% PAR blocking, 50% energy)
        f_dir = max(0.0, min(1.0, rad / 400.0))
        es_shade = 0.24 - 0.09 * f_dir
        tau_opt = (1.0 - es_shade * se) * (1.0 - 0.99 * sb)
        sensor_shade = 1.0 - k_par_shade * (day_frac ** 1.1) * ((dens / 42.0) ** 0.3)
        par_sim = par_out * k_par_sol * tau_opt * max(0.55, sensor_shade) + led * 196.5

        v_eff = 0.65 * vl + 0.35 * vw
        screen_vent_block = (1.0 - 0.76 * se) * (1.0 - 0.80 * sb)
        g_vent = 0.00050 + k_vent * v_eff * (0.45 + 0.35 * wind) * screen_vent_block
        u_eff = u_cov * (1.0 - 0.47 * se) * (1.0 - 0.50 * sb)

        if tp > 15.0:
            T_pipe_eff = tp
        else:
            T_pipe_eff = T + (T_pipe_eff - T) * math.exp(-dt / 1500.0)
        q_pipe = k_pipe * max(0.0, T_pipe_eff - T)
        q_led = led * 62.5 * k_led_h
        q_sol = rad * tau_sol * tau_opt
        q_sky = k_sky * heat_em * (1.0 - 0.65 * se) * (1.0 - 0.75 * sb)

        ah_sat = _abs_hum(T, 100.0)
        hd = max(0.0, ah_sat - ah)
        m_tr = k_tr * lai * (0.00075 * hd + 0.000016 * par_sim)
        m_fog = min(0.0611, k_fog * (hd - (hd_sp + 2.5))) if (hd_sp is not None and hd_sp > 0.5 and hd > hd_sp + 2.5) else 0.0
        q_lat = 2450.0 * (m_tr + m_fog)

        u_scale_eff = 1.28 * (u_cov / 3.875)
        q_cov, m_cond, t_cov, _t_sky = solve_cover_node(
            T, ah, t_out, rh_out, wind, heat_em, se, sb, u_scale_eff
        )
        u_lin = q_cov / (T - t_cov) if abs(T - t_cov) > 0.1 else 2.5 * u_scale_eff
        u_lin = max(0.3, min(15.0, u_lin))

        g_th = u_lin + 1200.0 * g_vent + u_adj + h_mass
        q_in = q_sol * 0.72 + q_pipe + q_led - q_lat
        T_eq = (u_lin * t_cov + 1200.0 * g_vent * t_out + u_adj * t_adj + h_mass * T_mass + q_in) / max(1.0, g_th)
        T = T + (1.0 - math.exp(-g_th * dt / cap_th)) * (T_eq - T)
        T_mass = T_mass + ((q_sol * 0.28 + h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)) * dt) / cap_mass

        ah_out = _abs_hum(t_out, rh_out)
        ah_eq = ah_out + (m_tr + m_fog - m_cond) / max(1e-4, g_vent)
        ah = max(1.0, ah + (1.0 - math.exp(-g_vent * dt / h_mean)) * (ah_eq - ah))
        rh_sim = _rh_from_ah(T, ah)

        co2_in = (co2_dose * 1000.0 / dt) * 545.0
        co2_upt = 0.00010 * lai * par_sim / (par_sim + 260.0) * 545.0
        g_c = max(0.00045, g_vent * k_co2_v)
        co2_eq = 420.0 + (co2_in - co2_upt) / g_c
        co2 = max(280.0, min(1500.0, co2 + (1.0 - math.exp(-g_c * dt / h_mean)) * (co2_eq - co2)))

        # Closed-loop cumulative energy & dwarf tomato fruit accumulation
        cum_heat_cl += (2.0 * max(0.0, tp - T) if tp > 15.0 else 0.0) * dt / 3.6e6
        cum_led_cl += (led * 62.5) * dt / 3.6e6
        par_canopy_cl = par_out * 0.48 * tau_opt + led * 196.5
        lai_crop_cl = (0.40 + 2.8 * (day_frac ** 0.72)) * ((dens / 36.0) ** 0.55)
        light_int_cl = 1.0 - math.exp(-0.72 * lai_crop_cl)
        f_light_cl = (par_canopy_cl * light_int_cl) / (par_canopy_cl * light_int_cl + 180.0)
        f_co2_cl = co2 / (co2 + 420.0)
        f_temp_cl = max(0.20, 1.0 - ((T - 21.5) / 12.0) ** 2)
        gdd_cl += max(0.0, T - 10.0) * (dt / 86400.0)
        if gdd_cl > 165.0:
            fruit_dm_cl += (0.062 * f_light_cl * f_co2_cl * f_temp_cl * (dt / 3600.0)) / ((max(14.0, dens) / 30.0) ** 0.55)

        se_t += (T - ta_m) ** 2
        se_rh += (rh_sim - rh_m) ** 2
        se_vl += (act.lee_vent_pct - vl_m * 100.0) ** 2
        se_tp += (tp - tp_m) ** 2
        se_es += (act.energy_screen_pct - se_m * 100.0) ** 2
        se_bs += (act.blackout_screen_pct - sb_m * 100.0) ** 2
        n_t += 1
        if par_m is not None:
            se_par += (par_sim - par_m) ** 2
            n_par += 1
        if co2_m is not None and 250 <= co2_m <= 1800:
            se_co2 += (co2 - co2_m) ** 2
            n_co2 += 1

        if (slot(ts) - slot(rows[0][0])) % 12 == 0 or i == len(rows) - 1:
            ripen_cl = max(0.0, min(0.96, 1.0 / (1.0 + math.exp(-(gdd_cl - 620.0) / 65.0))))
            fw_tot_cl = fruit_dm_cl / 0.068
            fw_pot_cl = fw_tot_cl * ripen_cl
            yield_cl = (fw_tot_cl * dens) / 1000.0
            hourly_cl.append({
                "t_cl": round(T, 2),
                "rh_cl": round(rh_sim, 1),
                "par_cl": round(par_sim, 1),
                "co2_cl": round(co2, 0),
                "vl_cl": round(act.lee_vent_pct, 1),
                "tp_cl": round(tp, 1),
                "se_cl": round(act.energy_screen_pct, 1),
                "sb_cl": round(act.blackout_screen_pct, 1),
                "heat_cl": round(cum_heat_cl, 2),
                "led_cl": round(cum_led_cl, 2),
                "yield_cl": round(yield_cl, 2),
                "fw_pot_cl": round(fw_pot_cl, 1),
            })

    rmse_cl = {
        "t": round(math.sqrt(se_t / max(1, n_t)), 2),
        "rh": round(math.sqrt(se_rh / max(1, n_t)), 2),
        "par": round(math.sqrt(se_par / max(1, n_par)), 1),
        "co2": round(math.sqrt(se_co2 / max(1, n_co2)), 1),
        "lee_vent_rmse": round(math.sqrt(se_vl / max(1, n_t)), 1),
        "pipe_temp_rmse": round(math.sqrt(se_tp / max(1, n_t)), 1),
        "energy_screen_rmse": round(math.sqrt(se_es / max(1, n_t)), 1),
        "blackout_screen_rmse": round(math.sqrt(se_bs / max(1, n_t)), 1),
    }
    return rmse_cl, hourly_cl


def evaluate_iisi_actuator_errors(name: str, weather: dict) -> dict[str, float]:
    """Evaluate calibrated Hoogendoorn IISI controller (setpoints/VIP -> actuators) on raw 5-min CSV."""
    ctrl = HoogendoornIISIComputer()
    se_vl = se_vw = se_tp = se_es = se_bs = 0.0
    ae_es = ae_led = 0.0
    n_v = n_es = n_bs = n_led = 0
    initialized = False
    with open(DATA_DIR / f"{name}.csv", "r", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            ts = r["time"][:16]
            if ts not in weather:
                continue
            ta = _f(r.get("compartment/air_temperature"))
            rh = _f(r.get("compartment/relative_humidity"))
            if ta is None or rh is None or ta < 10.0 or ta > 36.0:
                continue
            h_sp = _f(r.get("compartment/heating_temperature_vip"))
            vl_sp = _f(r.get("compartment/ventilation_temperature_lee_side_vip"))
            vw_sp = _f(r.get("compartment/ventilation_temperature_wind_side_vip"))
            hd_sp = _f(r.get("compartment/humidity_deficit_vip"), 4.0)
            min_vl = _f(r.get("compartment/minimum_window_position_lee_side_vip"), 0.0)
            min_tp = _f(r.get("compartment/minimum_pipe_temperature_vip"), 0.0)
            es_sp = _f(r.get("compartment/screen_energy/screen_position_vip"), 0.0)
            bs_sp = _f(r.get("compartment/screen_blackout/screen_position_vip"), 0.0)
            led_sp = _f(r.get("compartment/lamps_activation_percentage_setpoint"), 0.0)
            vl_act = _f(r.get("compartment/window_position_lee_side"))
            vw_act = _f(r.get("compartment/window_position_wind_side"))
            tp_act = _f(r.get("compartment/heating_lower_circuit/pipe_temperature"))
            es_act = _f(r.get("compartment/screen_energy/screen_position"))
            bs_act = _f(r.get("compartment/screen_blackout/screen_position"))
            led_act = _f(r.get("compartment/lamps_activation_percentage"))
            co2_act = _f(r.get("compartment/co2_concentration"), 500.0)
            if None in (h_sp, vl_sp, vl_act, vw_act, tp_act):
                continue
            if not initialized:
                ctrl.state.lee_vent_pct = vl_act
                ctrl.state.wind_vent_pct = vw_act
                ctrl.state.pipe_temp_c = tp_act
                ctrl.state.pump_on = tp_act > 15.0
                if es_act is not None:
                    ctrl.state.energy_screen_pct = es_act
                if bs_act is not None:
                    ctrl.state.blackout_screen_pct = bs_act
                initialized = True
            t_out, _rh_out, rad, _par_out, wind, rain, _hem = weather[ts]
            act = ctrl.step(
                t_air_c=ta,
                rh_pct=rh,
                co2_ppm=co2_act,
                t_out_c=t_out,
                wind_m_s=wind,
                is_raining=rain > 0.5,
                global_rad_w_m2=rad,
                setpoints=IISISetpoints(
                    heating_temp_c=h_sp,
                    vent_lee_temp_c=vl_sp,
                    vent_wind_temp_c=vw_sp if vw_sp is not None else (vl_sp + 1.5),
                    min_lee_vent_pct=min_vl,
                    min_pipe_temp_c=min_tp,
                    hd_setpoint_gm3=hd_sp,
                    energy_screen_pct=es_sp,
                    blackout_screen_pct=bs_sp,
                    led_pct=led_sp,
                ),
                dt_s=300.0,
            )
            se_vl += (act.lee_vent_pct - vl_act) ** 2
            se_vw += (act.wind_vent_pct - vw_act) ** 2
            se_tp += (act.pipe_temp_c - tp_act) ** 2
            n_v += 1
            if es_act is not None:
                ae_es += abs(act.energy_screen_pct - es_act)
                se_es += (act.energy_screen_pct - es_act) ** 2
                n_es += 1
            if bs_act is not None:
                se_bs += (act.blackout_screen_pct - bs_act) ** 2
                n_bs += 1
            if led_act is not None:
                ae_led += abs(act.led_pct - led_act)
                n_led += 1
    return {
        "lee_vent_rmse": round(math.sqrt(se_vl / max(1, n_v)), 1),
        "wind_vent_rmse": round(math.sqrt(se_vw / max(1, n_v)), 1),
        "pipe_temp_rmse": round(math.sqrt(se_tp / max(1, n_v)), 1),
        "energy_screen_rmse": round(math.sqrt(se_es / max(1, n_es)), 1),
        "blackout_screen_rmse": round(math.sqrt(se_bs / max(1, n_bs)), 1),
        "screen_mae": round(ae_es / max(1, n_es), 1),
        "led_mae": round(ae_led / max(1, n_led), 1),
    }


def main():
    weather = load_weather()
    ref_rows = load_team("reference", weather)

    # [cap_th, u_cov, k_vent, tau_sol, k_tr, k_fog, k_pipe, k_led_h, k_par_sol, k_par_shade, k_co2_v, u_adj, t_adj, h_mass, cap_mass, k_sky]
    p = [95000.0, 3.0, 0.011, 0.48, 0.65, 0.010, 2.0, 0.88, 0.39, 0.18, 0.70, 2.6, 20.6, 3.2, 320000.0, 0.25]
    scales = [22000.0, 0.5, 0.003, 0.06, 0.15, 0.004, 0.15, 0.06, 0.04, 0.06, 0.18, 0.5, 0.3, 0.8, 70000.0, 0.10]
    bounds = [
        (55000, 240000), (1.2, 5.2), (0.004, 0.04), (0.36, 0.68),
        (0.20, 1.5), (0.0, 0.03), (1.95, 2.35), (0.78, 1.00),
        (0.30, 0.52), (0.0, 0.35), (0.25, 1.8), (1.0, 5.0), (20.0, 21.4), (1.2, 10.0), (160000, 700000), (0.0, 0.60),
    ]

    # Keep native cadence for cumulative doses, controller dynamics and crop age.

    def loss(pp):
        r, _ = simulate_team(ref_rows, pp, record_hourly=False)
        return r["t"] + 0.14 * r["rh"] + 0.015 * r["par"] + 0.003 * r["co2"]

    best_l = loss(p)
    for rnd in range(3):
        for j in range(len(p)):
            step = scales[j] * (0.5 ** rnd)
            for sign in (-1, 1):
                cand = list(p)
                cand[j] = max(bounds[j][0], min(bounds[j][1], p[j] + sign * step))
                lv = loss(cand)
                if lv < best_l:
                    best_l = lv
                    p = cand

    print("Calibrated params (fit on reference only):", [round(x, 4) for x in p])

    out = {
        "meta": {
            "description": "AGC #4 Full-Cycle 6-Compartment Synchronized Simulation (Open-Loop, Hourly Resolution)",
            "calibration_team": "reference", "params": p, "step_s": 300,
            "mode": "conditional replay with recorded CO2 dosage and density",
            "led_max_elec_w_m2": 62.5,
            "pipe_formula": "P_pipe = 2.0 * (T_pipe - T_air) [W/m2]",
        },
        "teams": {},
    }

    for tid, label, color in TEAMS:
        rows = load_team(tid, weather)
        rmse, hourly = simulate_team(rows, p, record_hourly=True)
        rmse_cl, hourly_cl = simulate_team_closed_loop(rows, p)
        for h_row, cl_row in zip(hourly, hourly_cl):
            h_row.update(cl_row)
        dens_sched = []
        last_d = None
        for r in rows:
            if r[15] != last_d:
                dens_sched.append({"date": r[0][:10], "density": int(round(r[15]))})
                last_d = r[15]
        bias_t = sum(x["t_sim"] - x["t_act"] for x in hourly) / len(hourly)
        mean_a = sum(x["t_act"] for x in hourly) / len(hourly)
        mean_s = sum(x["t_sim"] for x in hourly) / len(hourly)
        std_a = math.sqrt(sum((x["t_act"] - mean_a) ** 2 for x in hourly) / len(hourly))
        std_s = math.sqrt(sum((x["t_sim"] - mean_s) ** 2 for x in hourly) / len(hourly))
        iisi_err = evaluate_iisi_actuator_errors(tid, weather)
        out["teams"][tid] = {
            "id": tid,
            "name": label,
            "color": color,
            "start": rows[0][0][:10],
            "end": rows[-1][0][:10],
            "days": round((slot(rows[-1][0])-slot(rows[0][0])+1)/288),
            "coverage": coverage(r[0] for r in rows),
            "density_schedule": dens_sched,
            "official_harvest": OFFICIAL_HARVEST[tid],
            "rmse_full": rmse,
            "rmse_cl": rmse_cl,
            "iisi_err": iisi_err,
            "bias_t": round(bias_t, 2),
            "series": hourly,
        }
        print(
            f"{tid:11s} Decoupled T={rmse['t']:.2f}C VL={iisi_err['lee_vent_rmse']:.1f}% ES={iisi_err['energy_screen_rmse']:.1f}% BS={iisi_err['blackout_screen_rmse']:.1f}% | "
            f"ClosedLoop T={rmse_cl['t']:.2f}C RH={rmse_cl['rh']:.1f}pp VL={rmse_cl['lee_vent_rmse']:.1f}%"
        )

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
    print(f"Wrote {OUT_JSON} ({OUT_JSON.stat().st_size / 1024.0:.1f} KB)")


if __name__ == "__main__":
    main()
