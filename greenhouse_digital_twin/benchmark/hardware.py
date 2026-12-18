"""Commercial greenhouse envelope & active HVAC hardware retrofit specifications.

1-to-1 Python counterpart of the 8 commercial retrofit modules in the 3D web
engine (docs/site/js/climate_crop_engine.js):
  1. Glazing & AR coating (single_glass, double_glass, poly_film, pc_sheet; AR 0/1/2)
  2. Exterior shade screen & summer whitewash
  3. Side-wall ventilation (none, std, large)
  4. Evaporative Pad & Fan cooling (exact isenthalpic wet-bulb bisection)
  5. Active heat-recovery dehumidifier (condensation removal + sensible recovery)
  6. Horizontal Air Flow (HAF) circulation fans
  7. Overhead grow-pipe heating circuit
  8. Inter-lighting LED + variable top-LED capacity (including 0 = no top LED)
"""
from __future__ import annotations

from dataclasses import dataclass
import math


COVER_MATERIALS: dict[str, dict[str, float]] = {
    "single_glass": {"u_mult": 1.00, "tau_mult": 1.00, "eps": 0.85},
    "double_glass": {"u_mult": 0.62, "tau_mult": 0.88, "eps": 0.85},
    "poly_film": {"u_mult": 1.08, "tau_mult": 0.92, "eps": 0.72},
    "pc_sheet": {"u_mult": 0.66, "tau_mult": 0.82, "eps": 0.82},
}

AR_COATINGS: dict[str, float] = {
    "none": 1.000,
    "single": 1.035,
    "double": 1.065,
}


@dataclass(frozen=True)
class HardwareRetrofitConfig:
    """Modular commercial greenhouse hardware configuration."""

    standalone: bool = True              # True: standalone greenhouse (u_adj=0); False: research block (u_adj=2.85)
    cover_material: str = "single_glass" # single_glass | double_glass | poly_film | pc_sheet
    ar_coating: str = "none"             # none | single | double
    whitewash_pct: float = 0.0           # 0..50% seasonal shading paint
    ext_shade_pct: float = 0.0           # 0..70% exterior shade screen (auto-deploys under high sun)
    leakage_m3_m2_h: float = 1.8         # natural infiltration [m3/m2/h]
    vent_area_mult: float = 1.0          # roof vent capacity multiplier
    side_vent_spec: str = "none"         # none | std | large
    forced_vent_m3_m2_h: float = 0.0     # exhaust fan capacity [m3/m2/h]
    pad_fan_spec: str = "none"           # none | std (72% eff) | high (85% eff)
    dehum_spec: str = "none"             # none | std | high
    haf_fan_spec: str = "none"           # none | std | high
    grow_pipe_spec: str = "none"         # none | 28 | 35
    top_led_max_par: float = 200.0       # 0 = no top LED [umol/m2/s]
    top_led_efficacy: float = 3.2        # [umol/J]
    inter_led_par: float = 0.0           # [umol/m2/s]
    max_pipe_temp_c: float = 65.0        # boiler max rail-pipe supply [C]
    co2_cap_kg_ha_h: float = 150.0       # CO2 dosing capacity [kg/ha/h]
    fog_cap_g_m2_h: float = 220.0        # high-pressure fogging capacity [g/m2/h]


def _esat_pa(t_c: float) -> float:
    return 610.78 * math.exp(17.2694 * t_c / (t_c + 237.3))


def _w_from_rh(t_c: float, rh_pct: float) -> float:
    p_v = _esat_pa(t_c) * max(1.0, min(100.0, rh_pct)) / 100.0
    return 0.62198 * p_v / max(1000.0, 101325.0 - p_v)


def _enthalpy_kj_kg(t_c: float, w_kg_kg: float) -> float:
    return 1.006 * t_c + w_kg_kg * (2501.0 + 1.86 * t_c)


def evaporative_pad_supply(t_out_c: float, rh_out_pct: float, eff: float) -> tuple[float, float]:
    """Exact isenthalpic wet-bulb bisection for evaporative pad supply air (T_supply [C], AH_supply [g/m3])."""
    w_out = _w_from_rh(t_out_c, rh_out_pct)
    h_out = _enthalpy_kj_kg(t_out_c, w_out)
    lo = max(-10.0, t_out_c - 30.0)
    hi = t_out_c
    for _ in range(18):
        mid = 0.5 * (lo + hi)
        if _enthalpy_kj_kg(mid, _w_from_rh(mid, 100.0)) > h_out:
            hi = mid
        else:
            lo = mid
    t_wb = 0.5 * (lo + hi)
    t_sup = t_out_c - eff * max(0.0, t_out_c - t_wb)
    w_sup = max(w_out, (h_out - 1.006 * t_sup) / (2501.0 + 1.86 * t_sup))
    w_sat = _w_from_rh(t_sup, 100.0)
    w_sup = min(w_sup, w_sat)
    ah_sup_g_m3 = w_sup * 1200.0
    return t_sup, ah_sup_g_m3
