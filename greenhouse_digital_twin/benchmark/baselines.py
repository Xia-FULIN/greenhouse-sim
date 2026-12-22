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

        crop = self.spec.crop_name
        profile = self.spec.region_profile
        prog = min(1.0, max(0.0, day_idx / max(1, self.spec.episode_days)))
        stage_idx = 0 if prog < 0.16 else (1 if prog < 0.42 else (2 if prog < 0.72 else 3))

        # Crop-specific 4-stage DLI, thermal & CO2 targets (dwarf_tomato preserves AGC #4 exact baseline)
        if crop == "cucumber":
            dli_target = (19.0, 22.5, 23.5, 22.0)[stage_idx]
        elif crop == "cherry_tomato":
            dli_target = (18.5, 21.5, 22.5, 21.0)[stage_idx]
        elif crop == "lettuce":
            dli_target = (12.5, 15.5, 16.0, 14.0)[stage_idx]
        else:
            dli_target = 16.5 if profile == "beijing" else 17.5
        dli_deficit = max(0.0, dli_target - self.prev_nat_dli)

        # Valley tariff window (23:00-07:00) vs peak window
        is_valley = hour >= 23.0 or hour < 7.0
        is_peak_surge = env.task_spec.tariff.dynamic_peak_mult > 1.0 and (16.0 <= hour < 21.0)
        is_day = 7.0 <= hour < 19.0

        # LED decision: prioritize valley electricity + heat recovery when cold
        if env.retrofit.top_led_max_par <= 0:
            led = 0.0
        elif is_valley and dli_deficit > 1.5 and w.t_out < 18.0:
            led = min(1.0, dli_deficit / (6.0 if crop in ("cucumber", "cherry_tomato") else 7.0))
        elif (
            (7.0 <= hour < 16.0)
            and (not is_peak_surge)
            and w.rad < (110.0 if crop in ("cucumber", "cherry_tomato") else 100.0)
            and dli_deficit > (3.0 if crop in ("cucumber", "cherry_tomato") else 3.5)
        ):
            led = min(
                0.85 if crop in ("cucumber", "cherry_tomato") else 0.75,
                dli_deficit / (8.5 if crop in ("cucumber", "cherry_tomato") else 9.0),
            )
        else:
            led = 0.0

        # Screen control: 95% energy screen at night/cold; blackout screen when night LED active (light pollution + 50% heat saving)
        es = 0.95 if (w.rad < 30.0 and w.t_out < 15.0) else (0.40 if (w.rad > 650.0 and w.t_out > 32.0) else 0.0)
        bs = 0.95 if (led > 0.1 and w.rad < 5.0 and w.t_out < 16.0) else 0.0

        # Temperature setpoint: crop-specific 4-stage thermal schedules
        if crop == "lettuce":
            day_t = (19.0, 19.0, 18.5, 17.5)[stage_idx]
            night_t = (14.5, 13.5, 13.0, 12.5)[stage_idx]
            t_heat = day_t if (is_day or led > 0.2) else night_t
            vent_band = 3.5 if w.t_out < 20.0 else 1.5
        elif crop == "cucumber":
            day_t = (21.5, 22.5, 22.5, 22.0)[stage_idx]
            night_t = (17.5, 18.0, 18.0, 17.0)[stage_idx]
            t_heat = day_t if (is_day or led > 0.2) else night_t
            vent_band = 3.5 if w.t_out < 18.0 else 1.8
        elif crop == "cherry_tomato":
            day_t = (20.5, 20.5, 21.0, 20.5)[stage_idx]
            night_t = (16.0, 15.5, 16.0, 15.5)[stage_idx]
            t_heat = day_t if (is_day or led > 0.2) else night_t
            vent_band = 3.5 if w.t_out < 18.0 else 1.5
        else:
            t_heat = 20.0 if (is_day or led > 0.2) else 16.0
            vent_band = 4.0 if w.t_out < 18.0 else 1.5

        # CO2 enrichment: strong when lit & vents likely closed, scaled by crop demand
        lit = (w.rad > 35.0) or (led > 0.15)
        if lit and w.t_out < 26.0:
            if crop in ("cucumber", "cherry_tomato"):
                co2_sp = 1000.0 if w.t_out < 18.0 else 750.0
            elif crop == "lettuce":
                co2_sp = 780.0 if w.t_out < 18.0 else 600.0
            else:
                co2_sp = 850.0 if w.t_out < 18.0 else 650.0
        else:
            co2_sp = 420.0

        return _pack_setpoint(t_heat, vent_band, co2_sp, led, es, bs)


class EconomicMPCController(BaseController):
    """24-hour Tariff- & DLI-Aware Receding-Horizon Economic MPC baseline.

    Uses a 24-hour weather & electricity tariff preview to schedule supplemental
    LED lighting into off-peak valley windows (harvesting LED waste heat inside
    closed screens), while optimizing 2-hour temperature, CO2, and screen setpoints
    against marginal photosynthesis value and energy costs.
    """

    name = "Economic-MPC"

    def reset(self, spec: TaskSpec) -> None:
        super().reset(spec)
        self._cached_act: np.ndarray | None = None
        self._replan_interval = 12  # re-plan every 1 hour

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        if self._cached_act is not None and (env.step_idx % self._replan_interval != 0):
            return self._cached_act

        # 1. 24-hour lookahead for natural DLI & electricity tariff arbitrage
        h24 = min(288, env.total_steps - env.step_idx)
        ws24 = [env.weather[env.step_idx + k] for k in range(h24)]
        prices24 = [env._elec_price(w.hour_of_day) for w in ws24]
        min_eprice_24h = min(prices24) if prices24 else 0.20
        mean_eprice_24h = sum(prices24) / max(1, len(prices24))
        nat_dli_24h = sum(w.par_out * env.hw.par_sol_trans * env._opt_mult * env.dt_s for w in ws24) / 1e6

        # 2. 2-hour control horizon
        horizon = min(24, env.total_steps - env.step_idx)
        ws = ws24[:horizon]
        mean_rad = sum(w.rad for w in ws) / max(1, horizon)
        mean_tout = sum(w.t_out for w in ws) / max(1, horizon)
        mean_eprice = sum(prices24[:horizon]) / max(1, horizon)
        tf = env.task_spec.tariff
        is_lettuce = self.spec.crop_name == "lettuce"
        dli_target = 14.0 if is_lettuce else 17.5
        dli_deficit = max(0.0, dli_target - nat_dli_24h)

        # Valley-tariff & peak-avoidance LED eligibility (also suppress LED if semi-closed chiller is cooling)
        has_chiller = env.retrofit.chiller_cap_w_m2 > 0.0
        is_cooling_regime = has_chiller and (mean_tout > 22.0 or (mean_rad > 350.0 and mean_tout > 16.0))
        is_valley_window = mean_eprice <= min_eprice_24h * 1.15
        is_peak_window = mean_eprice >= mean_eprice_24h * 1.20
        if env.retrofit.top_led_max_par <= 0 or is_peak_window or (dli_deficit < 1.0) or is_cooling_regime:
            led_candidates = (0.0,)
        elif is_valley_window:
            led_candidates = (0.0, 0.5, 1.0)
        elif mean_rad < 90.0 and dli_deficit > 4.0:
            led_candidates = (0.0, 0.5)
        else:
            led_candidates = (0.0,)

        # Candidate discrete regimes (heat_sp, co2_sp, led)
        is_day_h = mean_rad > 20.0
        t_candidates = (14.5, 17.5, 19.5) if is_lettuce else ((17.5, 19.5, 21.0) if is_day_h else (15.5, 17.0, 19.0))
        co2_candidates = (420.0, 650.0, 850.0)

        best_score = -1e18
        best_act = None
        if has_chiller:
            # Semi-closed HVAC coordination: close shade screen under intense sun to shave chiller peak load
            es = 0.95 if (mean_rad < 30.0 and mean_tout < 14.5) else (0.55 if (mean_rad > 480.0 and mean_tout > 24.0) else 0.0)
        else:
            es = 0.95 if (mean_rad < 30.0 and mean_tout < 14.5) else (0.35 if (mean_rad > 650.0 and mean_tout > 32.0) else 0.0)
        u_eff = 2.8 * env._u_cov_mult * (1.0 - 0.47 * es)
        led_kw = (env._led_max_elec_w + env._inter_led_elec_w) / 1000.0
        # Calibrated marginal photosynthetic revenue scaled by crop price & growing-area ratio
        rev_per_unit = self.spec.crop_price_eur_unit * env.hw.growing_area_ratio * (0.0022 if is_lettuce else 0.0040)

        for t_h in t_candidates:
            if has_chiller:
                # Allow safe daytime thermal drift up to 28.0C during peak/hot hours to shave chiller electricity
                target_cool_sp = 28.0 if (is_peak_window or mean_tout > 26.0) else 26.2
                vent_b = max(1.5, min(8.0, target_cool_sp - t_h))
            else:
                vent_b = 4.0 if mean_tout < 18.0 else 1.5
            for led in led_candidates:
                bs = 0.95 if (led > 0.1 and mean_rad < 5.0 and mean_tout < 16.0) else 0.0
                u_step = u_eff * (1.0 - 0.50 * bs)
                par_est = mean_rad * 2.05 * env.hw.par_sol_trans * env._opt_mult * (1.0 - 0.14 * es) + led * env.retrofit.top_led_max_par
                # Semi-closed greenhouses retain CO2 while chiller keeps vents sealed!
                co2_opts = (420.0,) if (par_est < 20.0 or (mean_tout > 26.0 and not has_chiller)) else co2_candidates
                for co2_sp in co2_opts:
                    t_est = max(t_h, mean_tout + 0.012 * mean_rad)
                    if has_chiller:
                        t_est = min(t_est, t_h + vent_b)
                    # LED waste heat offsets pipe heating when screens are closed!
                    led_heat_credit = led * env._led_max_elec_w * (0.65 if (es > 0.5 or bs > 0.5) else 0.35)
                    q_loss_w = max(0.0, u_step * (t_est - mean_tout) - 0.45 * mean_rad - led_heat_credit)
                    if env.retrofit.heat_pump_heating:
                        hp_cop = max(2.0, min(4.8, 3.8 + 0.05 * (mean_tout - 5.0)))
                        heat_cost_h = (q_loss_w / (1000.0 * hp_cop)) * mean_eprice
                    else:
                        heat_cost_h = (q_loss_w / 1000.0) * tf.heat_eur_kwh
                    q_cool_est = max(0.0, 0.45 * mean_rad * (1.0 - 0.19 * es) + u_step * max(0.0, mean_tout - t_est)) if has_chiller else 0.0
                    cool_cop = max(2.0, min(5.5, 4.8 - 0.07 * max(0.0, mean_tout - 20.0)))
                    cool_cost_h = (q_cool_est / (1000.0 * cool_cop)) * mean_eprice if has_chiller else 0.0
                    elec_cost_h = led * led_kw * mean_eprice + cool_cost_h
                    co2_cost_h = max(0.0, (co2_sp - 420.0) / 500.0) * 0.0022 * tf.co2_eur_kg
                    f_light = par_est / (par_est + (220.0 if is_lettuce else 180.0))
                    f_co2 = co2_sp / (co2_sp + 220.0)
                    f_temp = max(0.15, 1.0 - ((t_est - (20.0 if is_lettuce else 21.5)) / 11.5) ** 2)
                    # Bonus weight for valley LED when daily natural DLI is deficient
                    dli_weight = 1.25 if (led > 0.0 and is_valley_window and dli_deficit > 3.0) else 1.0
                    rev_h = rev_per_unit * 36.0 * dli_weight * f_light * f_co2 * f_temp
                    score = rev_h - heat_cost_h - elec_cost_h - co2_cost_h
                    if score > best_score:
                        best_score = score
                        best_act = _pack_setpoint(t_h, vent_b, co2_sp, led, es, bs)

        self._cached_act = best_act
        return best_act


def apply_physical_safety_shield(
    action: np.ndarray,
    env: GreenhouseBenchEnv,
) -> tuple[np.ndarray, bool]:
    """White-box horticultural safety filter (CBF-style climate guard) for any RL/MPC policy.

    Works in both `setpoint` (6-D) and `actuator` (7-D) control modes.
    Returns `(safe_action, intervened)` where `intervened` indicates whether the
    safety filter modified the raw action.
    """
    raw = np.asarray(action, dtype=np.float32)
    safe = raw.copy()
    w = env.weather[env.step_idx]
    t_in = float(env.T)
    rh_in = float(env.rh)
    is_lettuce = env.task_spec.crop_name == "lettuce"

    t_min_safe = 13.5 if is_lettuce else 16.0
    t_max_safe = 24.0 if is_lettuce else 28.5

    if env.control_mode == "setpoint":
        t_heat = 12.0 + float(safe[0]) * 14.0
        vent_band = 1.0 + float(safe[1]) * 7.0
        co2_sp = 420.0 + float(safe[2]) * 780.0
        led = float(safe[3])
        es = float(safe[4])
        bs = float(safe[5])

        # 1. Cold / frost protection + night thermal screen retention
        if t_heat < t_min_safe:
            t_heat = t_min_safe
        if t_in < t_min_safe + 0.5:
            t_heat = max(t_heat, t_min_safe + 1.5)
            vent_band = max(vent_band, 4.0)
            if w.rad < 25.0 and w.t_out < 12.0:
                es = max(es, 0.90)

        # 2. Extreme heat & blossom-drop guard
        if t_in > t_max_safe:
            t_heat = min(t_heat, t_min_safe)
            vent_band = 1.0
            led = 0.0
            es = 0.0
            bs = 0.0

        # 3. Condensation / Botrytis humidity purge guard
        if rh_in > 89.0:
            vent_band = min(vent_band, 2.0)
            if w.t_out < t_in - 2.0:
                t_heat = max(t_heat, t_min_safe + 1.5)

        # 4. Zero-wasted-CO2 interlock in darkness
        if w.rad < 10.0 and led < 0.05:
            co2_sp = 420.0

        safe = _pack_setpoint(t_heat, vent_band, co2_sp, led, es, bs)
    else:
        # 6-D direct actuator mode: [heat_pipe, vent, co2_valve, led, es, bs]
        if t_in < t_min_safe:
            safe[0] = max(float(safe[0]), 0.85)
            safe[1] = 0.0
            if w.rad < 25.0 and w.t_out < 12.0:
                safe[4] = max(float(safe[4]), 0.90)
        elif t_in > t_max_safe:
            safe[0] = 0.0
            safe[1] = 1.0
            safe[3] = 0.0
            safe[4] = 0.0
            safe[5] = 0.0
        if rh_in > 89.0:
            safe[1] = max(float(safe[1]), 0.35)
            if t_in < t_min_safe + 2.0:
                safe[0] = max(float(safe[0]), 0.40)
        if w.rad < 10.0 and float(safe[3]) < 0.05:
            safe[2] = 0.0
        safe = np.clip(safe, 0.0, 1.0)

    intervened = bool(np.max(np.abs(safe - raw)) > 1e-3)
    return safe, intervened


class SafetyShieldedController(BaseController):
    """Wraps any BaseController with the white-box physical safety filter."""

    def __init__(self, inner: BaseController) -> None:
        self.inner = inner
        self.name = f"{inner.name}+Shield"
        self.interventions = 0

    def reset(self, spec: TaskSpec) -> None:
        super().reset(spec)
        self.inner.reset(spec)
        self.interventions = 0

    def act(self, obs: np.ndarray, env: GreenhouseBenchEnv) -> np.ndarray:
        raw = self.inner.act(obs, env)
        safe, hit = apply_physical_safety_shield(raw, env)
        if hit:
            self.interventions += 1
        return safe


class ResidualControlWrapper:
    """Gymnasium-compatible Residual RL / Hybrid RL-MPC wrapper.

    Learns a bounded residual policy `delta in [-1, 1]^6` on top of any domain
    or optimization base controller (`EconomicMPCController` -> Hybrid RL-MPC,
    or `IDEASChampionController` -> Residual-IDEAS):

        a_exec = clip(a_base(obs) + residual_scale * delta, 0, 1)

    Optionally applies `apply_physical_safety_shield` before stepping the physics.
    """

    def __init__(
        self,
        env: GreenhouseBenchEnv,
        base_controller: BaseController,
        *,
        residual_scale: float = 0.25,
        use_safety_shield: bool = True,
    ) -> None:
        import gymnasium as gym
        from gymnasium import spaces

        self.env = env
        self.base_controller = base_controller
        self.residual_scale = float(residual_scale)
        self.use_safety_shield = bool(use_safety_shield)
        self.observation_space = env.observation_space
        self.action_space = spaces.Box(
            low=-np.ones(env.action_space.shape, dtype=np.float32),
            high=np.ones(env.action_space.shape, dtype=np.float32),
            dtype=np.float32,
        )
        self.metadata = getattr(env, "metadata", {})
        self.render_mode = None
        self._last_obs: np.ndarray | None = None
        self.spec = None

    def reset(self, *, seed: int | None = None, options: dict | None = None):
        obs, info = self.env.reset(seed=seed, options=options)
        self.base_controller.reset(self.env.task_spec)
        self._last_obs = obs
        return obs, info

    def step(self, residual_action: np.ndarray):
        delta = np.clip(np.asarray(residual_action, dtype=np.float32), -1.0, 1.0)
        base_act = self.base_controller.act(self._last_obs, self.env)
        combined = np.clip(base_act + self.residual_scale * delta, 0.0, 1.0).astype(np.float32)
        if self.use_safety_shield:
            combined, _ = apply_physical_safety_shield(combined, self.env)
        obs, reward, terminated, truncated, info = self.env.step(combined)
        self._last_obs = obs
        return obs, reward, terminated, truncated, info

    def close(self) -> None:
        self.env.close()


def make_residual_env(
    task_id: str = "L1-agc4-dwarf",
    *,
    base: str = "mpc",
    residual_scale: float = 0.25,
    use_safety_shield: bool = True,
    decision_interval_steps: int = 12,
    include_forecast: bool = True,
    reward_mode: str = "sparse_margin",
    **env_kwargs,
) -> "gym.Env":
    """Create a Gymnasium Env wrapping `GreenhouseBenchEnv` with a Residual RL layer."""
    import gymnasium as gym
    from gymnasium import spaces
    from greenhouse_digital_twin.benchmark.env import make_env

    base_map = {
        "mpc": EconomicMPCController,
        "ideas": IDEASChampionController,
        "rbc": RuleBasedController,
    }
    if base not in base_map:
        raise ValueError(f"Unsupported residual base: {base!r}")

    inner_env = make_env(
        task_id,
        control_mode="setpoint",
        decision_interval_steps=decision_interval_steps,
        include_forecast=include_forecast,
        reward_mode=reward_mode,
        **env_kwargs,
    )
    ctrl = base_map[base]()

    class _GymResidualEnv(gym.Env):
        metadata = {"render_modes": []}

        def __init__(self) -> None:
            super().__init__()
            self._wrapper = ResidualControlWrapper(
                inner_env,
                ctrl,
                residual_scale=residual_scale,
                use_safety_shield=use_safety_shield,
            )
            self.observation_space = self._wrapper.observation_space
            self.action_space = spaces.Box(
                low=-np.ones(inner_env.action_space.shape, dtype=np.float32),
                high=np.ones(inner_env.action_space.shape, dtype=np.float32),
                dtype=np.float32,
            )

        def reset(self, *, seed: int | None = None, options: dict | None = None):
            super().reset(seed=seed)
            return self._wrapper.reset(seed=seed, options=options)

        def step(self, action):
            return self._wrapper.step(action)

        def close(self) -> None:
            self._wrapper.close()

    return _GymResidualEnv()


ALL_BASELINES: list[type[BaseController]] = [
    RuleBasedController,
    ReferenceGrowerController,
    IDEASChampionController,
    EconomicMPCController,
]
