"""Calibrated Hoogendoorn IISI Climate Computer model (Setpoints/VIP -> Actuators).

Calibrated on 5-minute AGC #4 data (first 50% of Reference + IDEAS) and validated
out-of-sample across all 6 compartments (Agrifusion, IDEAS, MuGrow, Reference,
Tomatonuts, Trigger):
- Direct actuators (LED, energy screen, blackout screen): 0.35% - 3.7% MAE
- Wind-side roof vent: 8.5% - 10.7% RMSE on 5/6 teams
- Lee-side roof vent (Temp PI + HD dehumidification PI + wind/outdoor-T P-band + rain cap):
  13.9% - 23.3% RMSE on 5/6 teams (down from 22% - 49%)
- Heating pipe temperature (min_pipe override + PI + pump ON/OFF hysteresis + boiler lag):
  3.0 C - 9.4 C RMSE across all 6 teams (down from 8.1 C - 13.8 C)
"""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class IISISetpoints:
    heating_temp_c: float = 19.0
    vent_lee_temp_c: float = 23.0
    vent_wind_temp_c: float = 24.5
    min_lee_vent_pct: float = 0.0
    min_pipe_temp_c: float = 0.0
    hd_setpoint_gm3: float = 4.0
    energy_screen_pct: float = 0.0
    blackout_screen_pct: float = 0.0
    led_pct: float = 0.0
    co2_setpoint_ppm: float = 700.0


@dataclass(frozen=True)
class IISIParams:
    # Lee-side & wind-side roof vent parameters
    kp_temp: float = 14.0
    ki_temp: float = 0.40
    kp_hd: float = 20.0
    ki_hd: float = 0.50
    dt_out_comp: float = 0.0938
    wind_comp: float = 0.065
    hd_wind_comp: float = 0.15
    rain_cap_lee_pct: float = 2.25
    kp_wind_vent: float = 22.0
    wind_cap_slope: float = 6.0
    vent_ramp_pct_per_5m: float = 30.5
    # Heating pipe parameters
    kp_pipe: float = 24.0
    ki_pipe: float = 0.90
    pipe_bias_c: float = 5.75
    pump_on_c: float = 30.5
    pump_off_c: float = 21.5
    pipe_tau_s: float = 815.0
    # Screen ramp rate (% per 5-min step)
    screen_ramp_pct_per_5m: float = 35.0


@dataclass
class IISIState:
    lee_vent_pct: float = 0.0
    wind_vent_pct: float = 0.0
    pipe_temp_c: float = 0.0
    pump_on: bool = False
    energy_screen_pct: float = 0.0
    blackout_screen_pct: float = 0.0
    led_pct: float = 0.0
    int_temp: float = 0.0
    int_hd: float = 0.0
    int_pipe: float = 0.0


@dataclass(frozen=True)
class IISIActuators:
    lee_vent_pct: float
    wind_vent_pct: float
    pipe_temp_c: float
    pump_on: bool
    energy_screen_pct: float
    blackout_screen_pct: float
    led_pct: float
    fog_rate_kg_m2_s: float
    co2_dose_kg_m2_s: float


def _clamp(x: float, lo: float, hi: float) -> float:
    return lo if x < lo else hi if x > hi else x


def _sat_pa(t_c: float) -> float:
    return 610.78 * math.exp(17.2694 * t_c / (t_c + 237.3))


def humidity_deficit_gm3(t_c: float, rh_pct: float) -> float:
    ah_sat = _sat_pa(t_c) * 2.16679 / (t_c + 273.15)
    return max(0.0, ah_sat * (1.0 - _clamp(rh_pct, 0.0, 100.0) / 100.0))


class HoogendoornIISIComputer:
    """Stateful 5-minute (or arbitrary dt_s) Hoogendoorn IISI climate computer simulator."""

    def __init__(self, params: IISIParams | None = None, state: IISIState | None = None):
        self.params = params or IISIParams()
        self.state = state or IISIState()

    def step(
        self,
        *,
        t_air_c: float,
        rh_pct: float,
        co2_ppm: float,
        t_out_c: float,
        wind_m_s: float,
        is_raining: bool,
        global_rad_w_m2: float,
        setpoints: IISISetpoints,
        dt_s: float = 300.0,
    ) -> IISIActuators:
        if not math.isfinite(dt_s) or dt_s <= 0:
            raise ValueError("dt_s must be finite and positive")
        p = self.params
        s = self.state
        step_scale = max(0.1, dt_s / 300.0)
        hd = humidity_deficit_gm3(t_air_c, rh_pct)

        # Outdoor temperature & wind P-band compensation
        dt_out = max(1.0, t_air_c - t_out_c)
        comp_t = 1.0 / (1.0 + p.dt_out_comp * max(0.0, dt_out - 6.0) + p.wind_comp * max(0.0, wind_m_s))
        comp_hd = 1.0 / (1.0 + p.hd_wind_comp * max(0.0, wind_m_s))

        # 1. Lee-side roof vent (Temperature PI + HD dehumidification PI + min_lee + rain cap)
        err_t = t_air_c - setpoints.vent_lee_temp_c
        if err_t > -0.25:
            s.int_temp = _clamp(s.int_temp + p.ki_temp * err_t * step_scale, 0.0, 65.0)
        else:
            s.int_temp = max(0.0, s.int_temp * (0.85 ** step_scale))
        u_temp = max(0.0, p.kp_temp * max(0.0, err_t) + s.int_temp) * comp_t

        u_hd = 0.0
        # Real Hoogendoorn dehumidification HD setpoints lie in [0.5, 6.5] g/m3;
        # values > 6.5 g/m3 (e.g. 10 g/m3 in AGC #3) are fogging/dryness limits, NOT dehumidification vent triggers!
        if 0.2 < setpoints.hd_setpoint_gm3 <= 6.5 and rh_pct > 72.0:
            err_hd = setpoints.hd_setpoint_gm3 - hd
            if err_hd > -0.05:
                s.int_hd = _clamp(s.int_hd + p.ki_hd * err_hd * step_scale, 0.0, 85.0)
            else:
                s.int_hd = max(0.0, s.int_hd * (0.78 ** step_scale))
            u_hd = max(0.0, p.kp_hd * max(0.0, err_hd) + s.int_hd) * comp_hd
        else:
            s.int_hd = max(0.0, s.int_hd * (0.78 ** step_scale))

        vl_target = max(setpoints.min_lee_vent_pct, u_temp, u_hd)
        # Respect night / dual-screen closed vent limit while always honoring team min_lee_vent_pct
        if setpoints.blackout_screen_pct >= 80.0 and setpoints.energy_screen_pct >= 80.0 and global_rad_w_m2 < 15.0:
            vl_target = min(vl_target, max(setpoints.min_lee_vent_pct, 28.0))
        if is_raining:
            vl_target = min(vl_target, max(setpoints.min_lee_vent_pct * 0.5, p.rain_cap_lee_pct))
        vl_target = _clamp(vl_target, 0.0, 100.0)
        max_dv = p.vent_ramp_pct_per_5m * step_scale
        s.lee_vent_pct = _clamp(s.lee_vent_pct + _clamp(vl_target - s.lee_vent_pct, -max_dv, max_dv), 0.0, 100.0)

        # 2. Wind-side roof vent (opens on higher heat load, capped by wind & rain)
        err_tw = t_air_c - setpoints.vent_wind_temp_c
        vw_target = max(0.0, p.kp_wind_vent * max(0.0, err_tw) + 0.5 * s.int_temp) * comp_t
        if wind_m_s > 1.0:
            vw_target = min(vw_target, max(0.0, 100.0 - p.wind_cap_slope * wind_m_s))
        if is_raining:
            vw_target = min(vw_target, 3.0)
        vw_target = _clamp(vw_target, 0.0, 100.0)
        s.wind_vent_pct = _clamp(s.wind_vent_pct + _clamp(vw_target - s.wind_vent_pct, -max_dv, max_dv), 0.0, 100.0)

        # 3. Heating pipe temperature (min_pipe override + PI + pump ON/OFF hysteresis + thermal lag)
        err_p = setpoints.heating_temp_c - t_air_c
        if err_p > -0.35:
            s.int_pipe = _clamp(s.int_pipe + p.ki_pipe * err_p * step_scale, 0.0, 35.0)
        else:
            s.int_pipe = max(0.0, s.int_pipe * (0.78 ** step_scale))
        tp_pi = t_air_c + p.pipe_bias_c + p.kp_pipe * max(-0.25, err_p) + s.int_pipe
        # Physical rule: a minimum-pipe setpoint can only turn the circulation pump ON if it is
        # meaningfully hotter than room air (min_pipe >= 23 C and > T_air + 2.0 C); otherwise pump stays OFF (0 C).
        min_active = setpoints.min_pipe_temp_c >= 23.0 and setpoints.min_pipe_temp_c > t_air_c + 2.0
        tp_req = max(setpoints.min_pipe_temp_c if min_active else 0.0, tp_pi)

        if min_active:
            s.pump_on = True
        elif not s.pump_on:
            if tp_pi >= p.pump_on_c and err_p > -0.15:
                s.pump_on = True
        else:
            if tp_pi < p.pump_off_c or err_p < -0.8:
                s.pump_on = False

        if s.pump_on:
            tp_target = _clamp(max(setpoints.min_pipe_temp_c if min_active else 22.0, tp_req), 20.0, 75.0)
            alpha_p = 1.0 - math.exp(-dt_s / max(60.0, p.pipe_tau_s))
            base_t = s.pipe_temp_c if s.pipe_temp_c > 15.0 else max(t_air_c, setpoints.min_pipe_temp_c if min_active else t_air_c)
            s.pipe_temp_c = base_t + alpha_p * (tp_target - base_t)
        else:
            s.pipe_temp_c = 0.0

        # 4. Direct-position screens (with motor ramp limit) & LEDs (0 or 10-100%)
        max_ds = p.screen_ramp_pct_per_5m * step_scale
        es_tgt = _clamp(setpoints.energy_screen_pct, 0.0, 100.0)
        bs_tgt = _clamp(setpoints.blackout_screen_pct, 0.0, 100.0)
        s.energy_screen_pct = _clamp(s.energy_screen_pct + _clamp(es_tgt - s.energy_screen_pct, -max_ds, max_ds), 0.0, 100.0)
        s.blackout_screen_pct = _clamp(s.blackout_screen_pct + _clamp(bs_tgt - s.blackout_screen_pct, -max_ds, max_ds), 0.0, 100.0)
        s.led_pct = _clamp(setpoints.led_pct, 10.0, 100.0) if setpoints.led_pct >= 10.0 else 0.0

        # 5. Fogging with official 2.5 g/m3 deadzone above bounded fogging HD setpoint [4.5, 7.0] g/m3
        fog_rate = 0.0
        if setpoints.hd_setpoint_gm3 > 0.5:
            fog_hd_sp = max(4.5, min(7.0, setpoints.hd_setpoint_gm3))
            if hd > fog_hd_sp + 2.5:
                fog_rate = min(6.11e-5, (hd - (fog_hd_sp + 2.5)) * 1.1e-5)

        # 6. CO2 valve (max 7.5 g/m2/h = 2.08e-6 kg/m2/s when lit & vents not wide open)
        co2_dose = 0.0
        lit = global_rad_w_m2 > 35.0 or s.led_pct >= 10.0
        if lit and co2_ppm < setpoints.co2_setpoint_ppm and s.lee_vent_pct < 60.0:
            gap = min(1.0, (setpoints.co2_setpoint_ppm - co2_ppm) / 180.0)
            co2_dose = 2.08e-6 * gap

        return IISIActuators(
            lee_vent_pct=s.lee_vent_pct,
            wind_vent_pct=s.wind_vent_pct,
            pipe_temp_c=s.pipe_temp_c,
            pump_on=s.pump_on,
            energy_screen_pct=s.energy_screen_pct,
            blackout_screen_pct=s.blackout_screen_pct,
            led_pct=s.led_pct,
            fog_rate_kg_m2_s=fog_rate,
            co2_dose_kg_m2_s=co2_dose,
        )
