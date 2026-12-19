"""GreenhouseBench: Dual-mode Gymnasium environment for autonomous greenhouse control.

Supports:
  - control_mode="setpoint": 6-D high-level climate setpoints routed through the
    commercial Hoogendoorn IISI climate computer (fairly comparable to AGC teams
    and real commercial controllers).
  - control_mode="actuator": 6-D direct actuator positions [0..1] (comparable to
    GreenLight-Gym / academic RL benchmarks).
  - 4 crop models x 7 real weather packs x 8 modular hardware retrofits.
  - Economic net-margin primary reward + optional safety/wear penalties + full
    14-KPI evaluation dictionary + strict energy/moisture/CO2 balance diagnostics.
"""
from __future__ import annotations

import math
from typing import Any

import gymnasium as gym
from gymnasium import spaces
import numpy as np

from greenhouse_digital_twin.benchmark.hardware import (
    AR_COATINGS,
    COVER_MATERIALS,
    HardwareRetrofitConfig,
    evaporative_pad_supply,
)
from greenhouse_digital_twin.benchmark.tasks import TASKS, TaskSpec
from greenhouse_digital_twin.benchmark.weather import WeatherSeries, load_weather_pack
from greenhouse_digital_twin.control.iisi_climate_computer import (
    HoogendoornIISIComputer,
    IISISetpoints,
)
from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS,
    MicroclimateParams,
    _abs_hum,
    _rh_from_ah,
    solve_cover_node,
)


class GreenhouseBenchEnv(gym.Env):
    """Standard Gymnasium environment for GreenhouseBench."""

    metadata = {"render_modes": []}

    # Observation vector (16-D float32):
    # [0] T_air [C]       [1] RH_air [%]      [2] CO2 [ppm]       [3] PAR_in [umol/m2/s]
    # [4] T_mass [C]      [5] T_cover [C]     [6] T_out [C]       [7] RH_out [%]
    # [8] Rad_out [W/m2]  [9] Wind [m/s]      [10] Rain [0/1]     [11] sin(hour)
    # [12] cos(hour)      [13] Elec_price     [14] LAI [m2/m2]    [15] Progress [0..1]
    OBS_LOW = np.array(
        [-5.0, 5.0, 250.0, 0.0, -5.0, -25.0, -35.0, 5.0, 0.0, 0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0],
        dtype=np.float32,
    )
    OBS_HIGH = np.array(
        [60.0, 100.0, 2000.0, 2500.0, 60.0, 60.0, 55.0, 100.0, 1300.0, 30.0, 1.0, 1.0, 1.0, 1.0, 8.0, 1.0],
        dtype=np.float32,
    )
    # Optional 4-D 24-hour weather & tariff preview:
    # [16] mean_t_out_24h [C]  [17] nat_dli_24h [mol/m2/d]  [18] min_eprice_24h [EUR/kWh]  [19] rel_eprice_24h
    FC_LOW = np.array([-35.0, 0.0, 0.0, 0.0], dtype=np.float32)
    FC_HIGH = np.array([55.0, 60.0, 1.0, 5.0], dtype=np.float32)

    def __init__(
        self,
        task: str | TaskSpec = "L1-agc4-dwarf",
        *,
        control_mode: str = "setpoint",
        dt_s: int = 300,
        episode_days: int | None = None,
        safety_weight: float | None = None,
        retrofit: HardwareRetrofitConfig | None = None,
        reward_mode: str = "dense_phys",
        decision_interval_steps: int = 1,
        include_forecast: bool = False,
    ):
        super().__init__()
        if control_mode not in ("setpoint", "actuator"):
            raise ValueError(f"Unsupported control_mode: {control_mode!r}")
        if reward_mode not in ("dense_phys", "sparse_margin"):
            raise ValueError(f"Unsupported reward_mode: {reward_mode!r}")
        if dt_s <= 0:
            raise ValueError("dt_s must be positive")
        if decision_interval_steps <= 0:
            raise ValueError("decision_interval_steps must be positive")

        self.task_spec: TaskSpec = TASKS[task] if isinstance(task, str) else task
        self.control_mode = control_mode
        self.reward_mode = reward_mode
        self.decision_interval_steps = int(decision_interval_steps)
        self.include_forecast = bool(include_forecast)
        self.dt_s = int(dt_s)
        self.episode_days = int(episode_days if episode_days is not None else self.task_spec.episode_days)
        self.total_steps = int(round(self.episode_days * 86400 / self.dt_s))
        self.safety_weight = float(self.task_spec.safety_weight if safety_weight is None else safety_weight)
        self.retrofit: HardwareRetrofitConfig = retrofit or self.task_spec.retrofit

        self.params = MicroclimateParams()
        self.hw = EDITION_HARDWARE_SPECS[self.task_spec.hw_edition_key]
        self.weather: WeatherSeries = load_weather_pack(self.task_spec.weather_pack, dt_s=self.dt_s)
        self.crop = create_crop_model(self.task_spec.crop_name)
        self.iisi = HoogendoornIISIComputer()

        # Precompute retrofit optical/thermal constants for zero-overhead stepping
        cov = COVER_MATERIALS[self.retrofit.cover_material]
        ar_bonus = AR_COATINGS[self.retrofit.ar_coating]
        self._u_cov_mult = cov["u_mult"] * (1.80 / 1.28 if self.retrofit.standalone else 1.0)
        self._opt_mult = cov["tau_mult"] * ar_bonus * (1.0 - 0.01 * self.retrofit.whitewash_pct)
        self._u_adj = 0.0 if self.retrofit.standalone else self.params.u_adj
        self._g_leak = self.retrofit.leakage_m3_m2_h / 3600.0
        self._k_vent = self.params.k_vent * self.retrofit.vent_area_mult
        self._k_vent_side = 0.0042 if self.retrofit.side_vent_spec == "large" else (0.0026 if self.retrofit.side_vent_spec == "std" else 0.0)
        self._pad_eff = 0.85 if self.retrofit.pad_fan_spec == "high" else (0.72 if self.retrofit.pad_fan_spec == "std" else 0.0)
        self._dehum_g_s = (360.0 / 3600.0) if self.retrofit.dehum_spec == "high" else ((180.0 / 3600.0) if self.retrofit.dehum_spec == "std" else 0.0)
        self._haf_w_m2 = 2.8 if self.retrofit.haf_fan_spec == "high" else (1.5 if self.retrofit.haf_fan_spec == "std" else 0.0)
        self._grow_pipe_k = 0.90 if self.retrofit.grow_pipe_spec == "35" else (0.72 if self.retrofit.grow_pipe_spec == "28" else 0.0)
        self._led_max_elec_w = (self.retrofit.top_led_max_par / max(0.5, self.retrofit.top_led_efficacy)) if self.retrofit.top_led_max_par > 0 else 0.0
        self._inter_led_elec_w = (self.retrofit.inter_led_par / 3.4) if self.retrofit.inter_led_par > 0 else 0.0

        self._obs_low = np.concatenate([self.OBS_LOW, self.FC_LOW]) if self.include_forecast else self.OBS_LOW
        self._obs_high = np.concatenate([self.OBS_HIGH, self.FC_HIGH]) if self.include_forecast else self.OBS_HIGH
        self.observation_space = spaces.Box(low=self._obs_low, high=self._obs_high, dtype=np.float32)

        # Precompute O(1) 24-hour forecast arrays when enabled (matches 24h MPC information set)
        if self.include_forecast:
            h24 = max(1, int(round(86400 / self.dt_s)))
            n_tot = self.total_steps + h24 + 2
            t_arr = np.array([self.weather[k].t_out for k in range(n_tot)], dtype=np.float64)
            dli_arr = np.array(
                [self.weather[k].par_out * self.hw.par_sol_trans * self._opt_mult * self.dt_s / 1e6 for k in range(n_tot)],
                dtype=np.float64,
            )
            ep_arr = np.array([self._elec_price(self.weather[k].hour_of_day) for k in range(n_tot)], dtype=np.float64)
            t_cs = np.concatenate([[0.0], np.cumsum(t_arr)])
            dli_cs = np.concatenate([[0.0], np.cumsum(dli_arr)])
            ep_cs = np.concatenate([[0.0], np.cumsum(ep_arr)])
            idx = np.arange(self.total_steps + 1)
            self._fc_t_out = ((t_cs[idx + h24] - t_cs[idx]) / h24).astype(np.float32)
            self._fc_dli = (dli_cs[idx + h24] - dli_cs[idx]).astype(np.float32)
            mean_ep = (ep_cs[idx + h24] - ep_cs[idx]) / h24
            self._fc_min_ep = np.array([float(ep_arr[i : i + h24].min()) for i in idx], dtype=np.float32)
            self._fc_rel_ep = (ep_arr[idx] / np.maximum(1e-4, mean_ep)).astype(np.float32)
        # Normalized continuous action space in [0, 1]^6 for clean RL compatibility:
        # In "setpoint" mode:
        #   a[0]: heating setpoint [12..26 C]
        #   a[1]: vent deadband above heating [1..8 C]
        #   a[2]: CO2 target [420..1200 ppm]
        #   a[3]: top LED dimming [0..100 %]
        #   a[4]: energy screen target [0..100 %]
        #   a[5]: blackout screen target [0..100 %]
        # In "actuator" mode:
        #   a[0]: heating pipe command [0..1 -> T_air..max_pipe_temp]
        #   a[1]: roof vent opening [0..1]
        #   a[2]: CO2 valve opening [0..1]
        #   a[3]: top LED dimming [0..1]
        #   a[4]: energy screen position [0..1]
        #   a[5]: blackout screen position [0..1]
        self.action_space = spaces.Box(low=0.0, high=1.0, shape=(6,), dtype=np.float32)

        self._rng = np.random.default_rng(0)
        self._reset_state_vars()

    def _reset_state_vars(self) -> None:
        self.step_idx = 0
        self.T = 19.5
        self.T_mass = 19.5
        self.T_cover = 15.0
        self.ah = _abs_hum(19.5, 72.0)
        self.rh = 72.0
        self.co2 = 500.0
        self.par_in = 0.0
        self.lai = 0.35
        self.T_pipe_eff = 19.5
        self.prev_act = np.zeros(6, dtype=np.float64)
        self.prev_yield_val = 0.0
        self.prev_raw_yield_kg = 0.0
        self.crop_health = 1.0
        self.cum_yield_kg_m2 = 0.0
        self.cum_revenue_eur = 0.0
        self.cum_heat_kwh = 0.0
        self.cum_elec_kwh = 0.0
        self.cum_co2_kg = 0.0
        self.cum_water_l_m2 = 0.0
        self.cum_cost_eur = 0.0
        self.cum_co2_emiss_kg = 0.0
        self.heat_stress_h = 0.0
        self.cold_stress_h = 0.0
        self.cond_risk_h = 0.0
        self.act_wear = 0.0
        # Energy/moisture balance closure diagnostics
        self.bal_e_in_j = 0.0
        self.bal_e_out_j = 0.0
        self.bal_e_init_j = self.params.cap_th * self.T + self.params.cap_mass * self.T_mass
        self.bal_m_in_g = 0.0
        self.bal_m_out_g = 0.0
        self.bal_m_init_g = self.params.h_mean * self.ah

    def _elec_price(self, hour: float) -> float:
        tf = self.task_spec.tariff
        if 7.0 <= hour < 23.0:
            # Optional afternoon peak surge in L3 dynamic tariff
            if tf.dynamic_peak_mult > 1.0 and 16.0 <= hour < 21.0:
                return tf.elec_peak_eur_kwh * tf.dynamic_peak_mult
            return tf.elec_peak_eur_kwh
        return tf.elec_valley_eur_kwh

    def _yield_to_kg_m2(self, yield_val: float) -> float:
        if self.task_spec.crop_name == "lettuce":
            # g/head * heads/m2 * growing_area_ratio / 1000 -> kg/m2 greenhouse floor
            return (yield_val * self.task_spec.density_m2 * self.hw.growing_area_ratio) / 1000.0
        if self.task_spec.crop_name == "dwarf_tomato":
            # g/pot * pots/m2 * growing_area_ratio / 1000 -> kg/m2 greenhouse floor
            return (yield_val * self.task_spec.density_m2 * self.hw.growing_area_ratio) / 1000.0
        return yield_val

    def _make_obs(self) -> np.ndarray:
        w = self.weather[self.step_idx]
        t_obs = self.T
        rh_obs = self.rh
        co2_obs = self.co2
        # L3 sensor fault injection (dropout or drift)
        if self.task_spec.sensor_fault_prob > 0.0:
            if self._rng.random() < self.task_spec.sensor_fault_prob:
                t_obs = self.T + self.task_spec.sensor_drift_c
                rh_obs = min(100.0, max(5.0, self.rh + 6.0))
        ang = 2.0 * math.pi * (w.hour_of_day / 24.0)
        obs_list = [
            t_obs,
            rh_obs,
            co2_obs,
            self.par_in,
            self.T_mass,
            self.T_cover,
            w.t_out,
            w.rh_out,
            w.rad,
            w.wind,
            w.rain,
            math.sin(ang),
            math.cos(ang),
            self._elec_price(w.hour_of_day),
            self.lai,
            min(1.0, self.step_idx / max(1, self.total_steps)),
        ]
        if self.include_forecast:
            fi = min(self.step_idx, self.total_steps)
            obs_list.extend([
                float(self._fc_t_out[fi]),
                float(self._fc_dli[fi]),
                float(self._fc_min_ep[fi]),
                float(self._fc_rel_ep[fi]),
            ])
        obs = np.array(obs_list, dtype=np.float32)
        return np.clip(obs, self._obs_low, self._obs_high)

    def reset(self, *, seed: int | None = None, options: dict[str, Any] | None = None) -> tuple[np.ndarray, dict[str, Any]]:
        super().reset(seed=seed)
        self._rng = np.random.default_rng(seed if seed is not None else 0)
        self.crop.reset()
        self.iisi = HoogendoornIISIComputer()
        self._reset_state_vars()
        w0 = self.weather[0]
        # Start near comfortable setpoint regardless of harsh winter/summer outdoor start
        self.T = 19.5 if self.task_spec.crop_name != "lettuce" else 17.5
        self.T_mass = self.T
        self.T_cover = 0.5 * (self.T + w0.t_out)
        self.ah = _abs_hum(self.T, 72.0)
        self.rh = 72.0
        self.T_pipe_eff = self.T
        self.bal_e_init_j = self.params.cap_th * self.T + self.params.cap_mass * self.T_mass
        self.bal_m_init_g = self.params.h_mean * self.ah
        return self._make_obs(), {"task_id": self.task_spec.task_id, "control_mode": self.control_mode}

    def step(self, action: np.ndarray) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        a = np.clip(np.asarray(action, dtype=np.float64), 0.0, 1.0)
        tot_reward = 0.0
        terminated = False
        for _ in range(self.decision_interval_steps):
            r_sub, terminated = self._step_single(a)
            tot_reward += r_sub
            if terminated:
                break
        info: dict[str, Any] = {}
        if terminated:
            info["kpis"] = self.episode_kpis()
        return self._make_obs(), float(tot_reward), terminated, False, info

    def _step_single(self, a: np.ndarray) -> tuple[float, bool]:
        w = self.weather[self.step_idx]
        dt_s = float(self.dt_s)
        p = self.params
        hw = self.hw
        ret = self.retrofit

        # 1. Resolve physical actuators from either setpoint or direct actuator mode
        if self.control_mode == "setpoint":
            heat_sp = 12.0 + 14.0 * a[0]
            vent_sp = heat_sp + 1.0 + 7.0 * a[1]
            co2_sp = 420.0 + 780.0 * a[2]
            led_sp = 100.0 * a[3]
            es_sp = 100.0 * a[4]
            bs_sp = 100.0 * a[5]
            act_iisi = self.iisi.step(
                t_air_c=self.T,
                rh_pct=self.rh,
                co2_ppm=self.co2,
                t_out_c=w.t_out,
                wind_m_s=w.wind,
                is_raining=w.rain > 0.5,
                global_rad_w_m2=w.rad,
                setpoints=IISISetpoints(
                    heating_temp_c=heat_sp,
                    vent_lee_temp_c=vent_sp,
                    vent_wind_temp_c=vent_sp + 1.5,
                    min_lee_vent_pct=0.0,
                    min_pipe_temp_c=0.0,
                    hd_setpoint_gm3=4.5,
                    energy_screen_pct=es_sp,
                    blackout_screen_pct=bs_sp,
                    led_pct=led_sp,
                ),
                dt_s=dt_s,
            )
            vl = act_iisi.lee_vent_pct / 100.0
            vw = act_iisi.wind_vent_pct / 100.0
            tp = min(ret.max_pipe_temp_c, act_iisi.pipe_temp_c)
            se = act_iisi.energy_screen_pct / 100.0
            sb = act_iisi.blackout_screen_pct / 100.0
            led = (act_iisi.led_pct / 100.0) if ret.top_led_max_par > 0 else 0.0
            co2_valve = None
        else:
            tp = self.T + a[0] * max(0.0, ret.max_pipe_temp_c - self.T) if a[0] > 0.02 else 0.0
            vl = a[1]
            vw = max(0.0, a[1] - 0.35) * (0.0 if w.rain > 0.5 else 1.0)
            co2_valve = a[2]
            co2_sp = 0.0
            led = a[3] if ret.top_led_max_par > 0 else 0.0
            se = a[4]
            sb = a[5]

        # 2. Exterior shade + optics (verified Svensson LUXOUS 1547 D FR & OBSCURA 9950 FR W)
        ext_shade_active = (ret.ext_shade_pct / 100.0) if (ret.ext_shade_pct > 0 and w.rad > 500.0 and self.T > 27.0) else 0.0
        ext_shade_mult = 1.0 - ext_shade_active
        f_dir = max(0.0, min(1.0, w.rad / 400.0))
        lux_t = (1.0 - f_dir) * 0.85 + f_dir * 0.87
        tau_opt = (1.0 - (1.0 - lux_t) * se) * (1.0 - 0.999 * sb)
        tau_th = (1.0 - 0.19 * se) * (1.0 - 0.99 * sb)
        inter_par = ret.inter_led_par * led if ret.inter_led_par > 0 else 0.0
        self.par_in = w.par_out * hw.par_sol_trans * self._opt_mult * ext_shade_mult * tau_opt + led * ret.top_led_max_par + inter_par
        q_sol = p.tau_sol * self._opt_mult * ext_shade_mult * w.rad * tau_th

        # 3. Ventilation + Side-vent + Forced exhaust + Evaporative Pad & Fan (interlocked with roof vents!)
        pad_on = (self._pad_eff > 0.0) and (self.T > 26.0)
        if pad_on:
            # Commercial interlock: close roof/side vents when evaporative pad-and-fan is running
            vl = 0.0
            vw = 0.0
        scr_vent_block = (1.0 - 0.55 * se) * (1.0 - 0.72 * sb)
        side_open = (not pad_on) and (self._k_vent_side > 0.0) and (self.T > 21.5) and (w.rain < 0.2)
        side_frac = min(1.0, max(vl, vw, (self.T - 21.5) * 0.18)) if side_open else 0.0
        g_side = self._k_vent_side * side_frac * (0.45 + 0.35 * w.wind)
        g_forced = (ret.forced_vent_m3_m2_h / 3600.0) if ((not pad_on) and ret.forced_vent_m3_m2_h > 0 and self.T > 25.0) else 0.0
        g_vent = self._g_leak + g_forced + g_side + self._k_vent * (vl + 0.65 * vw) * (0.45 + 0.35 * w.wind) * scr_vent_block

        g_pad = (55.0 / 3600.0) if pad_on else 0.0
        if pad_on:
            t_pad_sup, ah_pad_sup = evaporative_pad_supply(w.t_out, w.rh_out, self._pad_eff)
            pad_elec_w = 6.5 if ret.pad_fan_spec == "high" else 4.5
        else:
            t_pad_sup, ah_pad_sup = w.t_out, _abs_hum(w.t_out, w.rh_out)
            pad_elec_w = 0.0

        # 4. Crop physiological step
        hd = max(0.0, _abs_hum(self.T, 100.0) - self.ah)
        day_elapsed = (self.step_idx * dt_s) / 86400.0
        crop_out = self.crop.step(
            t_air_c=self.T,
            hd_gm3=hd,
            co2_ppm=self.co2,
            par_canopy_umol=self.par_in,
            density=self.task_spec.density_m2,
            growing_area_ratio=hw.growing_area_ratio,
            day_elapsed=day_elapsed,
            dt_s=dt_s,
        )
        self.lai = crop_out.lai

        # 5. Heating pipe + LED + Active Dehumidifier + Fogging
        if tp > 15.0:
            self.T_pipe_eff = tp
        else:
            self.T_pipe_eff = self.T + (self.T_pipe_eff - self.T) * math.exp(-dt_s / 1800.0)
        q_pipe = (p.k_pipe_low + self._grow_pipe_k) * max(0.0, self.T_pipe_eff - self.T)
        q_led = (led * self._led_max_elec_w + (led * self._inter_led_elec_w if ret.inter_led_par > 0 else 0.0)) * hw.lamp_heat_frac

        dehum_on = (self._dehum_g_s > 0.0) and (self.rh > 82.0)
        m_dehum = self._dehum_g_s if dehum_on else 0.0
        q_dehum_recov = m_dehum * 2450.0 * 0.85 if dehum_on else 0.0
        dehum_elec_w = (m_dehum * 2450.0 / 2.8) if dehum_on else 0.0

        fog_max_g_s = ret.fog_cap_g_m2_h / 3600.0
        m_fog = min(fog_max_g_s, p.k_fog * (hd - 7.0)) if (hd > 7.0 and not pad_on) else 0.0
        q_lat = 2450.0 * (crop_out.transpiration_g_m2_s + m_fog)

        # 6. White-box Lewis Cover Node + 2-node exact exponential thermal integration
        u_scale_eff = p.u_cov_scale * self._u_cov_mult
        q_cov, m_cond, t_cov, _t_sky = solve_cover_node(
            self.T, self.ah, w.t_out, w.rh_out, w.wind, w.heat_em, se, sb, u_scale_eff
        )
        self.T_cover = t_cov
        u_lin = max(0.3, min(15.0, q_cov / (self.T - t_cov) if abs(self.T - t_cov) > 0.1 else 2.5 * u_scale_eff))
        g_th = u_lin + 1200.0 * (g_vent + g_pad) + self._u_adj + p.h_mass
        q_gain = q_sol * 0.72 + q_pipe + q_led + q_dehum_recov - q_lat
        T_eq = (
            u_lin * t_cov
            + 1200.0 * (g_vent * w.t_out + g_pad * t_pad_sup)
            + self._u_adj * hw.default_t_adj_c
            + p.h_mass * self.T_mass
            + q_gain
        ) / max(1.0, g_th)
        alpha_t = -math.expm1(-g_th * dt_s / p.cap_th)
        T_prev = self.T
        T_mass_prev = self.T_mass
        self.T = T_prev + alpha_t * (T_eq - T_prev)
        q_mass = q_sol * 0.28 + p.h_mass * (self.T - T_mass_prev) + (0.45 * (hw.default_t_adj_c - T_mass_prev) if not ret.standalone else 0.0)
        self.T_mass = T_mass_prev + (q_mass * dt_s) / p.cap_mass

        # Record step energy balance (exact midpoint flux accounting)
        t_mid = 0.5 * (T_prev + self.T)
        self.bal_e_in_j += (q_sol + q_pipe + q_led + q_dehum_recov) * dt_s
        self.bal_e_out_j += (
            u_lin * (t_mid - t_cov)
            + 1200.0 * (g_vent * (t_mid - w.t_out) + g_pad * (t_mid - t_pad_sup))
            + self._u_adj * (t_mid - hw.default_t_adj_c)
            + q_lat
            + (0.45 * (T_mass_prev - hw.default_t_adj_c) if not ret.standalone else 0.0)
        ) * dt_s

        # 7. Exact exponential moisture integration (zero-vent analytical limit preserved)
        ah_out = _abs_hum(w.t_out, w.rh_out)
        g_air_tot = g_vent + g_pad
        ah_sup = (g_vent * ah_out + g_pad * ah_pad_sup) / g_air_tot if g_air_tot > 0 else ah_out
        m_src = crop_out.transpiration_g_m2_s + m_fog - m_cond - m_dehum
        mix_h = -math.expm1(-g_air_tot * dt_s / p.h_mean)
        src_scale = (mix_h / g_air_tot) if g_air_tot > 1e-9 else (dt_s / p.h_mean)
        ah_prev = self.ah
        self.ah = max(1.0, ah_prev + mix_h * (ah_sup - ah_prev) + src_scale * m_src)
        self.rh = _rh_from_ah(self.T, self.ah)

        ah_mid = 0.5 * (ah_prev + self.ah)
        self.bal_m_in_g += (crop_out.transpiration_g_m2_s + m_fog) * dt_s
        self.bal_m_out_g += (g_air_tot * (ah_mid - ah_sup) + m_cond + m_dehum) * dt_s

        # 8. CO2 balance & dosing
        max_co2_kg_m2 = (ret.co2_cap_kg_ha_h / 10000.0) * (dt_s / 3600.0)
        if co2_valve is not None:
            dose_kg_m2 = co2_valve * max_co2_kg_m2
        elif co2_sp > 420.0 and self.co2 < co2_sp:
            req_ppm_s = (co2_sp - self.co2) * (p.h_mean / dt_s) + max(0.0, g_air_tot * p.k_co2_v * (co2_sp - 420.0)) + crop_out.co2_uptake_g_m2_s * 545.0
            dose_kg_m2 = max(0.0, min(max_co2_kg_m2, (req_ppm_s / 545.0) * (dt_s / 1000.0)))
        else:
            dose_kg_m2 = 0.0
        co2_in = (dose_kg_m2 * 1000.0 / dt_s) * 545.0
        co2_upt = crop_out.co2_uptake_g_m2_s * 545.0
        g_c = max(1e-6, g_air_tot * p.k_co2_v)
        mix_c = -math.expm1(-g_c * dt_s / p.h_mean)
        self.co2 = max(280.0, min(1800.0, self.co2 + mix_c * (420.0 - self.co2) + (mix_c / g_c) * (co2_in - co2_upt)))

        # 9. Resource, economic, carbon & safety KPI accounting
        heat_kwh = (q_pipe * dt_s) / 3.6e6
        aux_elec_w = self._haf_w_m2 + pad_elec_w + dehum_elec_w + (2.5 if g_forced > 0 else 0.0)
        elec_kwh = ((led * (self._led_max_elec_w + self._inter_led_elec_w) + aux_elec_w) * dt_s) / 3.6e6
        water_l = ((crop_out.transpiration_g_m2_s + m_fog + (g_pad * max(0.0, ah_pad_sup - ah_out))) * dt_s) / 1000.0

        tf = self.task_spec.tariff
        e_price = self._elec_price(w.hour_of_day)
        step_cost = heat_kwh * tf.heat_eur_kwh + elec_kwh * e_price + dose_kg_m2 * tf.co2_eur_kg
        step_co2_emiss = heat_kwh * tf.heat_co2_kg_kwh + elec_kwh * tf.grid_co2_kg_kwh + dose_kg_m2

        # Irreversible extreme-stress physiology:
        #   - Blossom drop / pollen sterility above 34C (severe >38C, zero impact in normal <34C NL climates)
        #   - Botrytis / fungal disease loss under sustained RH > 92% with active condensation
        dt_h = dt_s / 3600.0
        if self.T > 34.0:
            self.crop_health = max(0.05, self.crop_health * math.exp(-0.0028 * ((self.T - 34.0) ** 1.5) * dt_h))
        if self.rh > 92.0 and m_cond > 0.002:
            self.crop_health = max(0.10, self.crop_health * math.exp(-0.0018 * (self.rh - 92.0) * dt_h))

        raw_yield_kg = self._yield_to_kg_m2(crop_out.yield_value)
        delta_raw_kg = max(0.0, raw_yield_kg - self.prev_raw_yield_kg)
        self.prev_raw_yield_kg = raw_yield_kg
        delta_yield_kg = delta_raw_kg * self.crop_health
        self.cum_yield_kg_m2 += delta_yield_kg
        self.prev_yield_val = crop_out.yield_value
        step_rev = delta_yield_kg * self.task_spec.crop_price_eur_unit

        # Safety & actuator wear diagnostics
        heat_viol = max(0.0, self.T - 30.0)
        cold_viol = max(0.0, 12.0 - self.T)
        cond_viol = max(0.0, self.rh - 90.0) / 10.0 + (0.5 if m_cond > 0.005 else 0.0)
        wear = float(np.abs(a - self.prev_act).sum())
        self.prev_act = a.copy()

        if self.T > 30.0:
            self.heat_stress_h += dt_h
        if self.T < 12.0:
            self.cold_stress_h += dt_h
        if self.rh > 90.0:
            self.cond_risk_h += dt_h
        self.act_wear += wear

        self.cum_heat_kwh += heat_kwh
        self.cum_elec_kwh += elec_kwh
        self.cum_co2_kg += dose_kg_m2
        self.cum_water_l_m2 += water_l
        self.cum_cost_eur += step_cost
        self.cum_revenue_eur += step_rev
        self.cum_co2_emiss_kg += step_co2_emiss

        safety_pen = self.safety_weight * dt_h * (0.15 * heat_viol + 0.15 * cold_viol + 0.08 * cond_viol) + 0.0005 * self.safety_weight * wear
        phys_shaping = 0.0
        if self.reward_mode == "dense_phys":
            # Physically grounded dense physiological credit prevents RL from reward-hacking
            # zero-heating collapse during the 25-40 day pre-fruiting vegetative phase.
            # Evaluation KPI `net_margin_eur_m2` remains 100% unshaped real economic margin.
            co2_upt_kg = max(0.0, crop_out.co2_uptake_g_m2_s) * dt_s / 1000.0
            phys_shaping += 0.25 * co2_upt_kg * 5.0 * self.crop_health * self.task_spec.crop_price_eur_unit
            if delta_yield_kg < 1e-7:
                t_opt_lo = 13.0 if self.task_spec.crop_name == "lettuce" else 15.0
                t_dev = max(0.0, min(1.0, (self.T - t_opt_lo) / 6.5)) * max(0.0, 1.0 - max(0.0, self.T - 26.5) / 8.0)
                phys_shaping += 0.0028 * dt_h * t_dev * self.crop_health * self.task_spec.crop_price_eur_unit
        reward = float(step_rev + phys_shaping - step_cost - safety_pen)

        self.step_idx += 1
        terminated = self.step_idx >= self.total_steps
        return reward, terminated

    def episode_kpis(self) -> dict[str, float]:
        """Standardized multi-objective & conservation KPI dictionary."""
        y_kg = max(1e-6, self.cum_yield_kg_m2)
        net_margin = self.cum_revenue_eur - self.cum_cost_eur
        tot_energy = self.cum_heat_kwh + self.cum_elec_kwh
        e_stored_end = self.params.cap_th * self.T + self.params.cap_mass * self.T_mass
        e_res_pct = abs((self.bal_e_in_j - self.bal_e_out_j) - (e_stored_end - self.bal_e_init_j)) / max(1.0, abs(self.bal_e_in_j) + abs(self.bal_e_out_j)) * 100.0
        m_stored_end = self.params.h_mean * self.ah
        m_res_pct = abs((self.bal_m_in_g - self.bal_m_out_g) - (m_stored_end - self.bal_m_init_g)) / max(1.0, abs(self.bal_m_in_g) + abs(self.bal_m_out_g)) * 100.0
        return {
            "net_margin_eur_m2": round(net_margin, 3),
            "revenue_eur_m2": round(self.cum_revenue_eur, 3),
            "cost_eur_m2": round(self.cum_cost_eur, 3),
            "yield_kg_m2": round(self.cum_yield_kg_m2, 3),
            "yield_native": round(self.prev_yield_val, 2),
            "heat_kwh_m2": round(self.cum_heat_kwh, 2),
            "elec_kwh_m2": round(self.cum_elec_kwh, 2),
            "co2_kg_m2": round(self.cum_co2_kg, 3),
            "water_l_m2": round(self.cum_water_l_m2, 1),
            "energy_per_kg_kwh": round(tot_energy / y_kg, 2),
            "carbon_kg_m2": round(self.cum_co2_emiss_kg, 2),
            "carbon_per_kg": round(self.cum_co2_emiss_kg / y_kg, 2),
            "heat_stress_h": round(self.heat_stress_h, 2),
            "cold_stress_h": round(self.cold_stress_h, 2),
            "cond_risk_h": round(self.cond_risk_h, 2),
            "crop_health_final": round(self.crop_health, 3),
            "actuator_wear": round(self.act_wear, 1),
            "energy_closure_err_pct": round(e_res_pct, 3),
            "moisture_closure_err_pct": round(m_res_pct, 3),
        }


def make_env(task_id: str = "L1-agc4-dwarf", **kwargs: Any) -> GreenhouseBenchEnv:
    return GreenhouseBenchEnv(task=task_id, **kwargs)
