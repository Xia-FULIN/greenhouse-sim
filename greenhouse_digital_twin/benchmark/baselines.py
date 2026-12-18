"""Official deterministic & optimization baselines for GreenhouseBench.

All controllers output normalized 6-D setpoint actions in [0, 1]^6:
  a[0]: heating setpoint [12..26 C]        -> (T_heat - 12) / 14
  a[1]: vent deadband above heat [1..8 C]  -> (dT_vent - 1) / 7
  a[2]: CO2 target [420..1200 ppm]         -> (CO2 - 420) / 780
  a[3]: top LED dimming [0..1]
  a[4]: energy screen target [0..1]
  a[5]: blackout screen target [0..1]
"""
from __future__ import annotations

import math
import numpy as np

from greenhouse_digital_twin.benchmark.env import GreenhouseBenchEnv
from greenhouse_digital_twin.benchmark.tasks import TaskSpec


def _pack_setpoint(heat_c: float, vent_band_c: float, co2_ppm: float, led: float, es: float, bs: float) -> np.ndarray:
    return np.clip(
        np.array(
            [
                (heat_c - 12.0) / 14.0,
                (vent_band_c - 1.0) / 7.0,
                (co2_ppm - 420.0) / 780.0,
                led,
                es,
                bs,
            ],
            dtype=np.float32,
        ),
        0.0,
        1.0,
    )


class BaseController:
    name: str = "base"

    def reset(self, spec: TaskSpec) -> None:
        self.spec = spec

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        raise NotImplementedError


class RuleBasedController(BaseController):
    """Standard commercial rule-based climate computer (RBC) baseline."""

    name = "RBC-Standard"

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        w = env.weather[env.step_idx]
        hour = w.hour_of_day
        is_day = 6.0 <= hour < 20.0
        is_lettuce = self.spec.crop_name == "lettuce"
        t_heat = (18.5 if is_day else 15.5) if is_lettuce else (20.5 if is_day else 17.5)
        vent_band = 3.0 if is_day else 3.5
        co2_sp = 750.0 if (is_day and w.rad > 40.0) else 450.0
        led = 0.85 if (6.0 <= hour < 20.0 and w.rad < 180.0) else 0.0
        es = 0.90 if (w.rad < 25.0 and w.t_out < 12.0) else 0.0
        bs = 0.0
        return _pack_setpoint(t_heat, vent_band, co2_sp, led, es, bs)


class ReferenceGrowerController(BaseController):
    """Conservative Dutch commercial grower (WUR Reference style) baseline."""

    name = "Grower-Reference"

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        w = env.weather[env.step_idx]
        hour = w.hour_of_day
        is_day = 7.0 <= hour < 19.0
        is_lettuce = self.spec.crop_name == "lettuce"
        t_heat = (17.5 if is_day else 14.5) if is_lettuce else (19.5 if is_day else 16.5)
        vent_band = 2.5 if is_day else 3.0
        co2_sp = 650.0 if (is_day and w.rad > 60.0) else 420.0
        led = 0.65 if (7.0 <= hour < 19.0 and w.rad < 120.0) else 0.0
        es = 0.95 if (w.rad < 35.0 and w.t_out < 14.0) else 0.0
        bs = 0.0
        return _pack_setpoint(t_heat, vent_band, co2_sp, led, es, bs)


class IDEASChampionController(BaseController):
    """Ported AGC #4 Champion Team IDEAS climate-adaptive strategy.

    Key principles:
      - Off-peak valley-tariff LED lighting (23:00-07:00) driven by daily natural
        DLI deficit, harvesting LED waste heat inside closed thermal screens.
      - Climate-adaptive DLI target (tighter in high-sun Beijing/Riyadh, richer
        in overcast Bleiswijk).
      - Aggressive sunset screen closure (95%) for thermal retention; daytime full
        opening for free solar gain; peak-tariff LED avoidance.
      - Adaptive CO2 enrichment scaled down when vents open widely.
    """

    name = "IDEAS-Champion"

    def reset(self, spec: TaskSpec) -> None:
        super().reset(spec)
        self.day_nat_dli = 0.0
        self.prev_nat_dli = 8.0
        self.last_day = -1

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        w = env.weather[env.step_idx]
        hour = w.hour_of_day
        day_idx = int((env.step_idx * env.dt_s) // 86400)
        if day_idx != self.last_day:
            if self.last_day >= 0:
                self.prev_nat_dli = self.day_nat_dli
            self.day_nat_dli = 0.0
            self.last_day = day_idx
        self.day_nat_dli += (w.par_out * env.hw.par_sol_trans * env.dt_s) / 1e6

        is_lettuce = self.spec.crop_name == "lettuce"
        profile = self.spec.region_profile
        dli_target = 14.0 if is_lettuce else (16.5 if profile == "beijing" else 17.5)
        dli_deficit = max(0.0, dli_target - self.prev_nat_dli)

        # Valley tariff window (23:00-07:00) vs peak window
        is_valley = hour >= 23.0 or hour < 7.0
        is_peak_surge = env.task_spec.tariff.dynamic_peak_mult > 1.0 and (16.0 <= hour < 21.0)
        is_day = 7.0 <= hour < 19.0

        # LED decision: prioritize valley electricity + heat recovery when cold
        if env.retrofit.top_led_max_par <= 0:
            led = 0.0
        elif is_valley and dli_deficit > 1.5 and w.t_out < 18.0:
            led = min(1.0, dli_deficit / 7.0)
        elif (7.0 <= hour < 16.0) and (not is_peak_surge) and w.rad < 100.0 and dli_deficit > 3.5:
            led = min(0.75, dli_deficit / 9.0)
        else:
            led = 0.0

        # Screen control: 95% energy screen at night/cold; blackout screen when night LED active (light pollution + 50% heat saving)
        es = 0.95 if (w.rad < 30.0 and w.t_out < 15.0) else (0.40 if (w.rad > 650.0 and w.t_out > 32.0) else 0.0)
        bs = 0.95 if (led > 0.1 and w.rad < 5.0 and w.t_out < 16.0) else 0.0

        # Temperature setpoint: exploit solar thermal inertia in daytime, conserve at night
        if is_lettuce:
            t_heat = 19.0 if (is_day or led > 0.2) else 14.5
            vent_band = 3.5 if w.t_out < 20.0 else 1.5
        else:
            t_heat = 20.0 if (is_day or led > 0.2) else 16.0
            vent_band = 4.0 if w.t_out < 18.0 else 1.5

        # CO2 enrichment: strong when lit & vents likely closed, taper when hot/venting
        lit = (w.rad > 35.0) or (led > 0.15)
        if lit and w.t_out < 26.0:
            co2_sp = 850.0 if w.t_out < 18.0 else 650.0
        else:
            co2_sp = 420.0

        return _pack_setpoint(t_heat, vent_band, co2_sp, led, es, bs)


class EconomicMPCController(BaseController):
    """Receding-horizon Economic MPC baseline (evaluates candidate setpoint regimes over a 2-hour lookahead).

    Re-plans every 1 hour (12 steps) using a fast analytic surrogate of the next 2 hours
    of weather, electricity tariff, heating cost, CO2 cost and marginal photosynthesis value.
    """

    name = "Economic-MPC"

    def reset(self, spec: TaskSpec) -> None:
        super().reset(spec)
        self._cached_act: np.ndarray | None = None
        self._replan_interval = 12  # every 1 hour

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        if self._cached_act is not None and (env.step_idx % self._replan_interval != 0):
            return self._cached_act

        # Look ahead 24 steps (2 hours) of weather
        horizon = min(24, env.total_steps - env.step_idx)
        ws = [env.weather[env.step_idx + k] for k in range(horizon)]
        mean_rad = sum(w.rad for w in ws) / max(1, horizon)
        mean_tout = sum(w.t_out for w in ws) / max(1, horizon)
        mean_eprice = sum(env._elec_price(w.hour_of_day) for w in ws) / max(1, horizon)
        tf = env.task_spec.tariff
        is_lettuce = self.spec.crop_name == "lettuce"

        # Candidate discrete regimes (heat_sp, vent_band, co2_sp, led)
        t_candidates = (14.5, 17.5, 20.0) if is_lettuce else (16.0, 19.0, 21.5)
        led_candidates = (0.0,) if env.retrofit.top_led_max_par <= 0 else (0.0, 0.5, 1.0)
        co2_candidates = (420.0, 650.0, 900.0)

        best_score = -1e18
        best_act = None
        es = 0.95 if (mean_rad < 35.0 and mean_tout < 14.0) else 0.0
        u_eff = 2.8 * env._u_cov_mult * (1.0 - 0.47 * es)
        led_kw = (env._led_max_elec_w + env._inter_led_elec_w) / 1000.0
        # Approximate EUR/h marginal revenue scaled by actual crop growing_area_ratio
        rev_per_unit = self.spec.crop_price_eur_unit * env.hw.growing_area_ratio * (0.0020 if is_lettuce else 0.0042)

        for t_h in t_candidates:
            vent_b = 4.0 if mean_tout < 18.0 else 1.5
            for led in led_candidates:
                bs = 0.95 if (led > 0.1 and mean_rad < 5.0 and mean_tout < 16.0) else 0.0
                par_est = mean_rad * 2.05 * env.hw.par_sol_trans * env._opt_mult * (1.0 - 0.14 * es) + led * env.retrofit.top_led_max_par
                if par_est < 15.0:
                    co2_opts = (420.0,)
                else:
                    co2_opts = co2_candidates
                for co2_sp in co2_opts:
                    # Estimate 2-hour net economic score
                    t_est = max(t_h, mean_tout + 0.012 * mean_rad)
                    q_loss_w = max(0.0, u_eff * (t_est - mean_tout) - 0.45 * mean_rad - led * env._led_max_elec_w * 0.45)
                    heat_cost_h = (q_loss_w / 1000.0) * tf.heat_eur_kwh
                    elec_cost_h = led * led_kw * mean_eprice
                    co2_cost_h = max(0.0, (co2_sp - 420.0) / 500.0) * 0.0025 * tf.co2_eur_kg
                    f_light = par_est / (par_est + (220.0 if is_lettuce else 180.0))
                    f_co2 = co2_sp / (co2_sp + 220.0)
                    f_temp = max(0.15, 1.0 - ((t_est - (20.0 if is_lettuce else 21.5)) / 11.5) ** 2)
                    rev_h = rev_per_unit * 36.0 * f_light * f_co2 * f_temp
                    score = rev_h - heat_cost_h - elec_cost_h - co2_cost_h
                    if score > best_score:
                        best_score = score
                        best_act = _pack_setpoint(t_h, vent_b, co2_sp, led, es, bs)

        self._cached_act = best_act
        return best_act


ALL_BASELINES: list[type[BaseController]] = [
    RuleBasedController,
    ReferenceGrowerController,
    IDEASChampionController,
    EconomicMPCController,
]
