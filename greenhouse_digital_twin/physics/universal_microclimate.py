"""Universal Venlo Greenhouse Microclimate Core (decoupled from crop species & edition hardware).

Design principle:
- ONE shared physical microclimate parameter set (`MicroclimateParams`) representing the
  Bleiswijk 96 m2 Venlo glasshouse envelope, vents, screens, and floor thermal mass.
- Edition-specific facility hardware (`HardwareSpec`: growing area ratio, grow-pipe circuit,
  lamp PAR/electrical specs, PAR sensor transmittance) comes directly from the 4 official
  MDPI Sensors papers & ReadMe docs — NOT fitted per team.
- Pluggable crop physiological & yield models (`BaseCropModel`) supply canopy LAI,
  transpiration, CO2 uptake, and harvest yield at every timestep.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Iterable

from greenhouse_digital_twin.control.iisi_climate_computer import (
    HoogendoornIISIComputer,
    IISISetpoints,
)
from greenhouse_digital_twin.crop.crop_models import BaseCropModel


def _esat(t_c: float) -> float:
    return 610.78 * math.exp(17.2694 * t_c / (t_c + 237.3))


def _abs_hum(t_c: float, rh_pct: float) -> float:
    return (_esat(t_c) * rh_pct / 100.0) * 2.16679 / (t_c + 273.15)


def _rh_from_ah(t_c: float, ah: float) -> float:
    ah_sat = _esat(t_c) * 2.16679 / (t_c + 273.15)
    return max(5.0, min(100.0, 100.0 * ah / max(1e-6, ah_sat)))


@dataclass(frozen=True)
class MicroclimateParams:
    """Shared Venlo 96 m2 physical envelope & airflow parameters (calibrated on AGC #4 Reference ONLY)."""

    cap_th: float = 84000.0
    u_cov: float = 3.875
    u_cov_scale: float = 1.28  # Jointly calibrated on AGC #4 Reference with Lewis Cover Node
    k_vent: float = 0.0060
    tau_sol: float = 0.466
    k_fog: float = 0.011
    k_pipe_low: float = 1.83   # Jointly calibrated on AGC #4 Reference (within 9% of doc p.25 2.0 W/m2/K)
    k_pipe_grow: float = 0.72  # smaller-diameter overhead grow pipe when installed (AGC #1 & #2)
    k_co2_v: float = 0.835
    u_adj: float = 2.85
    h_mass: float = 1.80
    cap_mass: float = 197500.0
    k_sky: float = 0.40
    h_mean: float = 4.20


@dataclass(frozen=True)
class HardwareSpec:
    """Known edition-level greenhouse hardware & sensor geometry from official Sensors papers."""

    edition: str
    growing_area_ratio: float     # effective canopy area / 96 m2 floor area
    has_grow_pipe: bool           # True for high-wire crops (AGC #1 & #2)
    lamp_max_par_umol: float      # full-load lamp PAR [umol/m2/s]
    lamp_max_elec_w_m2: float     # full-load electrical power [W/m2]
    lamp_heat_frac: float         # fraction of lamp electricity entering air as sensible heat
    par_sol_trans: float          # solar PAR transmittance to indoor PAR sensor
    par_sensor_shade: float       # late-cycle canopy shading of fixed-height PAR sensor
    default_t_adj_c: float        # fallback adjacent-compartment buffer temperature [C]


# Official hardware specs grounded in the 4 MDPI Sensors papers & ReadMe documentation
EDITION_HARDWARE_SPECS: dict[str, HardwareSpec] = {
    "agc1_cucumber": HardwareSpec(
        edition="agc1_cucumber",
        growing_area_ratio=0.65,     # High-wire cucumber (~62.5 / 96 m2)
        has_grow_pipe=True,
        lamp_max_par_umol=187.0,     # Official ReadMe: 187 umol/m2/s at 1.6 umol/J
        lamp_max_elec_w_m2=117.0,
        lamp_heat_frac=0.45,         # Significant convective heat rises above screen/roof
        par_sol_trans=0.45,
        par_sensor_shade=0.0,
        default_t_adj_c=22.0,
    ),
    "agc2_cherry_tomato": HardwareSpec(
        edition="agc2_cherry_tomato",
        growing_area_ratio=0.651,    # Official ReadMe: 62.5 / 96 m2
        has_grow_pipe=True,
        lamp_max_par_umol=197.0,     # Verified median Tot_PAR_Lamps at AssimLight > 90%
        lamp_max_elec_w_m2=140.0,    # HPS combined load (calibrated vs Resources.csv ElecHigh+ElecLow)
        lamp_heat_frac=0.40,
        par_sol_trans=0.48,          # Above-canopy PAR sensor
        par_sensor_shade=0.0,
        default_t_adj_c=21.5,
    ),
    "agc3_lettuce": HardwareSpec(
        edition="agc3_lettuce",
        growing_area_ratio=0.167,    # Official ReadMe: 16 / 96 m2
        has_grow_pipe=False,
        lamp_max_par_umol=270.0,     # Official AGC #3 dimmable Fluence LED (~270 umol/m2/s max)
        lamp_max_elec_w_m2=95.0,     # 270 / 2.85 umol/J
        lamp_heat_frac=0.58,
        par_sol_trans=0.38,          # Above-canopy lettuce PARin sensor (scales with whitewash tau_sol)
        par_sensor_shade=0.0,
        default_t_adj_c=18.0,        # Cool-season lettuce facility
    ),
    "agc4_dwarf_tomato": HardwareSpec(
        edition="agc4_dwarf_tomato",
        growing_area_ratio=0.310,    # Official Bleiswijk CAD: 3 * 1.62 * 6.12 / 96 m2
        has_grow_pipe=False,
        lamp_max_par_umol=196.5,     # 8 Fluence VYPR 4i LED
        lamp_max_elec_w_m2=62.5,
        lamp_heat_frac=0.78,
        par_sol_trans=0.35,          # Fixed 0.5m table PAR sensor
        par_sensor_shade=0.24,       # Dwarf tomato canopy shading late cycle
        default_t_adj_c=20.075,
    ),
}


@dataclass(frozen=True)
class StandardizedRow:
    """Unified 5-minute timestep record across all 4 AGC editions."""

    ts: str
    t_air: float
    rh_air: float
    par_in: float | None
    co2_air: float | None
    pipe_low: float
    pipe_grow: float
    en_scr: float      # 0..1
    blk_scr: float     # 0..1
    vent_lee: float    # 0..1
    vent_wind: float   # 0..1
    led: float         # 0..1
    hd_sp: float
    co2_dose: float  # kg/m² delivered in this interval
    density: float
    t_out: float
    rh_out: float
    rad: float
    par_out: float
    wind: float
    rain: float
    heat_em: float
    # VIP setpoints for closed-loop IISI evaluation
    heat_sp: float
    vent_lee_sp: float
    vent_wind_sp: float
    min_lee_vent: float
    min_pipe_temp: float
    en_scr_sp: float
    blk_scr_sp: float
    led_sp: float
    imputed: bool = False
    co2_sp: float = 0.0


def solve_cover_node(
    t_air: float,
    ah_air: float,
    t_out: float,
    rh_out: float,
    wind: float,
    heat_em: float | None,
    se: float,
    sb: float,
    u_cov_scale: float = 1.28,
) -> tuple[float, float, float, float]:
    """White-box glass cover energy & moisture balance (Lewis analogy).

    Explicitly solves cover temperature T_cov from indoor convection, outdoor wind
    convection, sky longwave radiation (T_sky), and latent warming from roof condensation.
    Returns: (q_cov_wm2, m_cond_gm2s, t_cov_c, t_sky_c).
    """
    cloud = max(0.0, min(1.0, (rh_out - 55.0) / 40.0))
    t_sky = t_out - 10.0 * (1.0 - 0.65 * cloud)
    if heat_em is not None and abs(heat_em) > 0.5:
        t_sky = t_out + max(-22.0, min(4.0, heat_em / 4.6))

    scr_th = (1.0 - 0.47 * se) * (1.0 - 0.50 * sb)
    scr_vap = (1.0 - 0.65 * se) * (1.0 - 0.75 * sb)
    h_out = (2.8 + 1.2 * max(0.1, wind)) * u_cov_scale
    h_rad = 4.6 * u_cov_scale

    t_cov = 0.5 * (t_air + t_out)
    m_cond = 0.0
    h_in = 3.0 * scr_th * u_cov_scale
    for _ in range(3):
        h_in = max(1.0, 1.86 * (abs(t_air - t_cov) ** (1.0 / 3.0))) * scr_th * u_cov_scale
        ah_cov = _abs_hum(t_cov, 100.0)
        m_cond = max(0.0, (h_in / 1206.0) * max(0.0, ah_air - ah_cov) * scr_vap)
        t_cov = (h_in * t_air + h_out * t_out + h_rad * t_sky + 2450.0 * m_cond) / max(1.0, h_in + h_out + h_rad)

    return h_in * (t_air - t_cov), m_cond, t_cov, t_sky


def exchange_inputs(hw, params, r, day_elapsed, se, sb, led, vl, vw):
    """Shared screen, light, cover and ventilation calculation for both Python paths.

    Screen optical & energy-saving constants grounded in Ludvig Svensson datasheets
    (AGC #4 official paper p. 4):
    - Top energy screen LUXOUS 1547 D FR: 47% energy saving, 15% direct / 24% diffuse shading
    - Bottom blackout screen OBSCURA 9950 FR W: 50% energy saving, 99% PAR blocking
    """
    f_dir = max(0.0, min(1.0, r.rad / 400.0))
    es_shade = 0.12 if hw.edition == "agc3_lettuce" else (0.24 - 0.09 * f_dir)
    bs_shade = 0.78 if (hw.edition == "agc3_lettuce" and r.rad > 100.0) else 0.99
    tau_opt = (1.0 - es_shade * se) * (1.0 - bs_shade * sb)
    tau_th = (1.0 - es_shade * se) * (1.0 - (0.35 if hw.edition == "agc3_lettuce" else 0.55) * sb)
    sol_elev_mult = 1.0 if hw.edition == "agc3_lettuce" else (1.0 + 0.14 * max(0.0, min(1.0, (r.rad - 300.0) / 500.0)))
    day_frac = min(1.0, day_elapsed / 48.0)
    sensor_shade = 1.0 - hw.par_sensor_shade * (day_frac ** 1.1) * ((max(10.0, r.density) / 42.0) ** 0.3)
    # For AGC #3, scale par_sol_trans proportionally to calibrated tau_sol (captures summer roof whitewash!)
    par_trans_eff = (hw.par_sol_trans * (params.tau_sol / 0.405)) if hw.edition == "agc3_lettuce" else hw.par_sol_trans
    par_sim = r.par_out * par_trans_eff * tau_opt * max(0.55, sensor_shade) + led * hw.lamp_max_par_umol
    par_canopy = r.par_out * (par_trans_eff if hw.edition == "agc3_lettuce" else 0.48) * tau_opt + led * hw.lamp_max_par_umol
    v_eff = 0.65 * vl + 0.35 * vw
    if hw.edition == "agc3_lettuce":
        screen_vent_block = (1.0 - 0.80 * (se ** 1.6)) * (1.0 - 0.82 * (sb ** 1.6))
    else:
        screen_vent_block = (1.0 - 0.72 * (se ** 3)) * (1.0 - 0.78 * (sb ** 3))
    g_vent = 0.00050 + params.k_vent * v_eff * (0.45 + 0.35 * r.wind) * screen_vent_block
    u_eff = params.u_cov * (1.0 - 0.47 * se) * (1.0 - 0.50 * sb)
    return par_sim, par_canopy, g_vent, u_eff, r.rad * params.tau_sol * sol_elev_mult * tau_th


class UniversalMicroclimateSimulator:
    """Runs Decoupled Physical or End-to-End Closed-Loop simulations for any crop + hardware spec."""

    def __init__(
        self,
        hardware: HardwareSpec,
        crop: BaseCropModel,
        params: MicroclimateParams | None = None,
    ):
        self.hw = hardware
        self.crop = crop
        self.p = params or MicroclimateParams()

    def run(
        self,
        rows: list[StandardizedRow],
        *,
        closed_loop: bool = False,
        dt_s: float = 300.0,
        initial=None,  # observation immediately preceding forecast inputs
        age_steps=0,
        trace=None,
        on_state=None,
        resume=None,
        pipe_heat_trace=None,  # optional interval pipe heat release in W/m2 of floor
    ) -> dict[str, float]:
        if not math.isfinite(dt_s) or dt_s <= 0:
            raise ValueError("dt_s must be finite and positive")
        if not rows:
            return {"t_rmse": float("nan"), "rh_rmse": float("nan"), "par_rmse": float("nan"), "yield_sim": 0.0}

        from .agc_time import slot
        self.crop.reset()
        p = self.p
        hw = self.hw

        obs = initial or rows[0]
        T = obs.t_air
        T_mass = T
        T_pipe_eff = max(T, obs.pipe_low)
        T_grow_eff = max(T, obs.pipe_grow)
        ah = _abs_hum(T, obs.rh_air)
        co2 = obs.co2_air if (obs.co2_air is not None and 250 <= obs.co2_air <= 1800) else 450.0

        # Dynamic facility neighbor buffer temperature: tracks slow 5-day average of heating/vent midpoint
        # (physically grounded: all 6 adjacent compartments grow the same crop at similar setpoints!)
        t_adj = hw.default_t_adj_c
        adj_alpha = 1.0 - math.exp(-dt_s / (5.0 * 86400.0))

        iisi = HoogendoornIISIComputer() if closed_loop else None
        if iisi is not None:
            iisi.state.lee_vent_pct = obs.vent_lee * 100.0
            iisi.state.wind_vent_pct = obs.vent_wind * 100.0
            iisi.state.pipe_temp_c = obs.pipe_low
            iisi.state.pump_on = obs.pipe_low > 15.0
            iisi.state.energy_screen_pct = obs.en_scr * 100.0
            iisi.state.blackout_screen_pct = obs.blk_scr * 100.0

        if resume is not None:
            self.crop, T_mass, t_adj = resume

        se_t = se_rh = se_par = se_co2 = se_vl = 0.0
        sum_bt = sum_brh = 0.0
        n_t = n_par = n_co2 = 0
        last_yield = 0.0

        for i, r in enumerate(rows):
            day_elapsed = (age_steps + slot(r.ts) - slot(rows[0].ts))/288 if dt_s == 300 else i*dt_s/86400
            rh_cur = _rh_from_ah(T, ah)

            # Update slow neighbor compartment buffer from setpoint regime (when available)
            if 10.0 <= r.heat_sp <= 28.0 and 12.0 <= r.vent_lee_sp <= 32.0:
                sp_mid = 0.5 * (r.heat_sp + r.vent_lee_sp)
                t_adj += adj_alpha * (max(14.5, min(23.5, sp_mid)) - t_adj)

            if closed_loop and iisi is not None:
                act = iisi.step(
                    t_air_c=T,
                    rh_pct=rh_cur,
                    co2_ppm=co2,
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
                vl = act.lee_vent_pct / 100.0
                vw = act.wind_vent_pct / 100.0
                tp = act.pipe_temp_c
                tpg = r.pipe_grow if hw.has_grow_pipe else 0.0
                se = act.energy_screen_pct / 100.0
                sb = act.blackout_screen_pct / 100.0
                led = act.led_pct / 100.0
                if not r.imputed:
                    se_vl += (act.lee_vent_pct - r.vent_lee * 100.0) ** 2
            else:
                vl, vw, tp, tpg, se, sb, led = (
                    r.vent_lee, r.vent_wind, r.pipe_low, r.pipe_grow, r.en_scr, r.blk_scr, r.led
                )

            par_sim, par_canopy, g_vent, u_eff, q_sol = exchange_inputs(hw, p, r, day_elapsed, se, sb, led, vl, vw)
            # Pluggable Crop Physiological & Yield Step
            ah_sat = _abs_hum(T, 100.0)
            hd = max(0.0, ah_sat - ah)
            crop_out = self.crop.step(
                t_air_c=T,
                hd_gm3=hd,
                co2_ppm=co2,
                par_canopy_umol=par_canopy,
                density=r.density,
                growing_area_ratio=hw.growing_area_ratio,
                day_elapsed=day_elapsed,
                dt_s=dt_s,
            )
            last_yield = crop_out.yield_value

            if tp > 15.0:
                T_pipe_eff = tp
            else:
                T_pipe_eff = T + (T_pipe_eff - T) * math.exp(-dt_s / 1500.0)
            q_pipe = p.k_pipe_low * max(0.0, T_pipe_eff - T)

            if hw.has_grow_pipe:
                if tpg > 15.0:
                    T_grow_eff = tpg
                else:
                    T_grow_eff = T + (T_grow_eff - T) * math.exp(-dt_s / 1200.0)
                q_pipe += p.k_pipe_grow * max(0.0, T_grow_eff - T)

            if pipe_heat_trace is not None:
                pipe_heat_trace.append(q_pipe)
            q_led = led * hw.lamp_max_elec_w_m2 * hw.lamp_heat_frac

            # White-box Cover Node (explicit T_cov, T_sky longwave, wind convection & Lewis roof condensation)
            u_scale_eff = p.u_cov_scale * (p.u_cov / 3.875)
            q_cov, m_cond, t_cov, _t_sky = solve_cover_node(
                T, ah, r.t_out, r.rh_out, r.wind, r.heat_em, se, sb, u_scale_eff
            )

            # Fogging (official 2.5 g/m3 deadzone above bounded fogging HD setpoint [4.5, 7.0] g/m3)
            m_fog = 0.0
            if r.hd_sp is not None and r.hd_sp > 0.5:
                fog_hd_sp = max(4.5, min(7.0, r.hd_sp))
                if hd > fog_hd_sp + 2.5:
                    m_fog = min(0.0611, p.k_fog * (hd - (fog_hd_sp + 2.5)))
            q_lat = 2450.0 * (crop_out.transpiration_g_m2_s + m_fog)

            # 2-node exact exponential thermal integration coupled to explicit Cover Node
            u_lin = q_cov / (T - t_cov) if abs(T - t_cov) > 0.1 else 2.5 * u_scale_eff
            u_lin = max(0.3, min(15.0, u_lin))
            g_th = u_lin + 1200.0 * g_vent + p.u_adj + p.h_mass
            q_in = q_sol * 0.72 + q_pipe + q_led - q_lat
            T_eq = (
                u_lin * t_cov
                + 1200.0 * g_vent * r.t_out
                + p.u_adj * t_adj
                + p.h_mass * T_mass
                + q_in
            ) / max(1.0, g_th)
            alpha_t = 1.0 - math.exp(-g_th * dt_s / p.cap_th)
            T = T + alpha_t * (T_eq - T)

            q_mass = q_sol * 0.28 + p.h_mass * (T - T_mass) + 0.45 * (t_adj - T_mass)
            T_mass = T_mass + (q_mass * dt_s) / p.cap_mass

            # Moisture balance with Lewis-analogy roof condensation sink
            ah_out = _abs_hum(r.t_out, r.rh_out)
            ah_eq = ah_out + (crop_out.transpiration_g_m2_s + m_fog - m_cond) / max(1e-4, g_vent)
            alpha_h = 1.0 - math.exp(-g_vent * dt_s / p.h_mean)
            ah = max(1.0, ah + alpha_h * (ah_eq - ah))
            rh_sim = _rh_from_ah(T, ah)

            # CO2 balance
            co2_in = (r.co2_dose * 1000.0 / dt_s) * 545.0
            co2_upt = crop_out.co2_uptake_g_m2_s * 545.0
            g_c = max(0.00045, g_vent * p.k_co2_v)
            co2_eq = 420.0 + (co2_in - co2_upt) / g_c
            alpha_c = 1.0 - math.exp(-g_c * dt_s / p.h_mean)
            co2 = max(280.0, min(1500.0, co2 + alpha_c * (co2_eq - co2)))

            if trace is not None:
                trace.append((T, rh_sim, co2))
            if on_state is not None:
                on_state(i, self.crop, T_mass, t_adj)
            # Accumulate errors
            if r.imputed:
                continue
            se_t += (T - r.t_air) ** 2
            se_rh += (rh_sim - r.rh_air) ** 2
            sum_bt += (T - r.t_air)
            sum_brh += (rh_sim - r.rh_air)
            n_t += 1
            if r.par_in is not None:
                se_par += (par_sim - r.par_in) ** 2
                n_par += 1
            if r.co2_air is not None and 250 <= r.co2_air <= 1800:
                se_co2 += (co2 - r.co2_air) ** 2
                n_co2 += 1

        out = {
            "t_rmse": round(math.sqrt(se_t / max(1, n_t)), 2),
            "t_bias": round(sum_bt / max(1, n_t), 2),
            "rh_rmse": round(math.sqrt(se_rh / max(1, n_t)), 1),
            "rh_bias": round(sum_brh / max(1, n_t), 1),
            "par_rmse": round(math.sqrt(se_par / max(1, n_par)), 1) if n_par > 0 else float("nan"),
            "co2_rmse": round(math.sqrt(se_co2 / max(1, n_co2)), 0) if n_co2 > 0 else float("nan"),
            "yield_sim": round(last_yield, 2),
            "yield_unit": self.crop.yield_unit,
            "days": round((n_t * dt_s) / 86400.0, 1),
        }
        if closed_loop:
            out["vl_rmse"] = round(math.sqrt(se_vl / max(1, n_t)), 1)
        return out
