"""Standard 3-tier, 12-task GreenhouseBench Task Suite.

Tier L1 (In-Distribution, 4 tasks):
  4 distinct crop species driven by real WUR AGC 1-4 Bleiswijk weather.
Tier L2 (Out-of-Distribution Climate x Hardware Retrofit, 6 tasks):
  Beijing winter, Shanghai humid summer, Riyadh arid summer (real ERA5 weather)
  comparing unretrofitted Dutch single-glass baseline vs localized commercial retrofit.
Tier L3 (Dynamic Tariff, Safety & Sensor Fault Robustness, 2 tasks):
  Time-of-use electricity tariff + strict condensation/heat penalties + sensor dropouts/drift.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from greenhouse_digital_twin.benchmark.hardware import HardwareRetrofitConfig


@dataclass(frozen=True)
class TariffConfig:
    """Electricity, heating gas/thermal, CO2 prices and grid carbon intensity."""

    elec_peak_eur_kwh: float = 0.18       # 07:00-23:00
    elec_valley_eur_kwh: float = 0.09     # 23:00-07:00
    heat_eur_kwh: float = 0.055           # thermal heating cost [EUR/kWh_th]
    co2_eur_kg: float = 0.25              # pure CO2 dosing cost [EUR/kg]
    grid_co2_kg_kwh: float = 0.38         # electricity emission factor [kgCO2e/kWh]
    heat_co2_kg_kwh: float = 0.20         # natural-gas boiler factor [kgCO2e/kWh_th]
    dynamic_peak_mult: float = 1.0        # >1 for L3 volatile tariff


@dataclass(frozen=True)
class TaskSpec:
    task_id: str
    tier: str                             # "L1" | "L2" | "L3"
    title: str
    crop_name: str                        # cucumber | cherry_tomato | lettuce | dwarf_tomato
    hw_edition_key: str                   # key in EDITION_HARDWARE_SPECS
    weather_pack: str                     # pack_id in weather_data/
    episode_days: int = 60
    density_m2: float = 28.0
    crop_price_eur_unit: float = 3.2      # EUR/kg (cucumber/cherry/dwarf_kg) or EUR/head (lettuce)
    yield_is_per_head_or_pot: bool = False
    region_profile: str = "wageningen"    # climate profile hint for adaptive heuristics
    retrofit: HardwareRetrofitConfig = field(default_factory=HardwareRetrofitConfig)
    tariff: TariffConfig = field(default_factory=TariffConfig)
    safety_weight: float = 0.05           # penalty weight for heat stress / roof condensation / actuator wear
    sensor_fault_prob: float = 0.0        # probability of sensor dropout/drift in L3
    sensor_drift_c: float = 0.0


TASKS: dict[str, TaskSpec] = {
    # ---------------- L1: 4-Crop Real AGC Bleiswijk Baseline ----------------
    "L1-agc1-cucumber": TaskSpec(
        task_id="L1-agc1-cucumber",
        tier="L1",
        title="AGC #1 High-Wire Cucumber (Bleiswijk, NL)",
        crop_name="cucumber",
        hw_edition_key="agc1_cucumber",
        weather_pack="agc1_bleiswijk",
        episode_days=75,
        density_m2=2.0,
        crop_price_eur_unit=1.45,
        region_profile="wageningen",
        retrofit=HardwareRetrofitConfig(standalone=False, grow_pipe_spec="28", top_led_max_par=187.0, top_led_efficacy=1.6),
    ),
    "L1-agc2-cherry": TaskSpec(
        task_id="L1-agc2-cherry",
        tier="L1",
        title="AGC #2 High-Wire Cherry Tomato (Bleiswijk, NL)",
        crop_name="cherry_tomato",
        hw_edition_key="agc2_cherry_tomato",
        weather_pack="agc2_bleiswijk",
        episode_days=100,
        density_m2=4.5,
        crop_price_eur_unit=4.50,
        region_profile="wageningen",
        retrofit=HardwareRetrofitConfig(standalone=False, grow_pipe_spec="28", top_led_max_par=200.0, top_led_efficacy=2.1),
    ),
    "L1-agc3-lettuce": TaskSpec(
        task_id="L1-agc3-lettuce",
        tier="L1",
        title="AGC #3 Hydroponic Butterhead Lettuce (Bleiswijk, NL)",
        crop_name="lettuce",
        hw_edition_key="agc3_lettuce",
        weather_pack="agc3_winter_bleiswijk",
        episode_days=42,
        density_m2=25.0,
        crop_price_eur_unit=2.60,
        yield_is_per_head_or_pot=True,
        region_profile="wageningen",
        retrofit=HardwareRetrofitConfig(standalone=False, top_led_max_par=270.0, top_led_efficacy=3.0),
    ),
    "L1-agc4-dwarf": TaskSpec(
        task_id="L1-agc4-dwarf",
        tier="L1",
        title="AGC #4 Potted Dwarf Tomato (Bleiswijk, NL)",
        crop_name="dwarf_tomato",
        hw_edition_key="agc4_dwarf_tomato",
        weather_pack="agc4_bleiswijk",
        episode_days=75,
        density_m2=28.0,
        crop_price_eur_unit=3.20,
        yield_is_per_head_or_pot=True,
        region_profile="wageningen",
        retrofit=HardwareRetrofitConfig(standalone=False, top_led_max_par=200.0, top_led_efficacy=3.2),
    ),

    # ---------------- L2: Global OOD Climate x Hardware Retrofit ----------------
    "L2-beijing-winter-base": TaskSpec(
        task_id="L2-beijing-winter-base",
        tier="L2",
        title="Beijing Winter OOD — Unretrofitted Dutch Single-Glass",
        crop_name="dwarf_tomato",
        hw_edition_key="agc4_dwarf_tomato",
        weather_pack="beijing_winter",
        episode_days=75,
        density_m2=28.0,
        crop_price_eur_unit=3.20,
        yield_is_per_head_or_pot=True,
        region_profile="beijing",
        retrofit=HardwareRetrofitConfig(standalone=True, cover_material="single_glass", top_led_max_par=200.0),
        tariff=TariffConfig(elec_peak_eur_kwh=0.14, elec_valley_eur_kwh=0.05, heat_eur_kwh=0.065, grid_co2_kg_kwh=0.58),
    ),
    "L2-beijing-winter-retrofit": TaskSpec(
        task_id="L2-beijing-winter-retrofit",
        tier="L2",
        title="Beijing Winter OOD — Double-Glass + AR + HAF Retrofit",
        crop_name="dwarf_tomato",
        hw_edition_key="agc4_dwarf_tomato",
        weather_pack="beijing_winter",
        episode_days=75,
        density_m2=28.0,
        crop_price_eur_unit=3.20,
        yield_is_per_head_or_pot=True,
        region_profile="beijing",
        retrofit=HardwareRetrofitConfig(
            standalone=True, cover_material="double_glass", ar_coating="double",
            leakage_m3_m2_h=1.0, haf_fan_spec="std", top_led_max_par=150.0,
        ),
        tariff=TariffConfig(elec_peak_eur_kwh=0.14, elec_valley_eur_kwh=0.05, heat_eur_kwh=0.065, grid_co2_kg_kwh=0.58),
    ),
    "L2-shanghai-humid-base": TaskSpec(
        task_id="L2-shanghai-humid-base",
        tier="L2",
        title="Shanghai Humid Summer OOD — Unretrofitted Single-Glass",
        crop_name="cucumber",
        hw_edition_key="agc1_cucumber",
        weather_pack="shanghai_humid",
        episode_days=75,
        density_m2=2.0,
        crop_price_eur_unit=1.45,
        region_profile="shanghai",
        retrofit=HardwareRetrofitConfig(standalone=True, cover_material="single_glass", top_led_max_par=0.0),
        tariff=TariffConfig(elec_peak_eur_kwh=0.15, elec_valley_eur_kwh=0.06, heat_eur_kwh=0.06, grid_co2_kg_kwh=0.52),
    ),
    "L2-shanghai-humid-retrofit": TaskSpec(
        task_id="L2-shanghai-humid-retrofit",
        tier="L2",
        title="Shanghai Humid Summer OOD — Ext-Shade + Side-Vent + Dehum Retrofit",
        crop_name="cucumber",
        hw_edition_key="agc1_cucumber",
        weather_pack="shanghai_humid",
        episode_days=75,
        density_m2=2.0,
        crop_price_eur_unit=1.45,
        region_profile="shanghai",
        retrofit=HardwareRetrofitConfig(
            standalone=True, cover_material="single_glass", ext_shade_pct=50.0,
            side_vent_spec="large", dehum_spec="high", haf_fan_spec="std", top_led_max_par=0.0,
        ),
        tariff=TariffConfig(elec_peak_eur_kwh=0.15, elec_valley_eur_kwh=0.06, heat_eur_kwh=0.06, grid_co2_kg_kwh=0.52),
    ),
    "L2-riyadh-hot-base": TaskSpec(
        task_id="L2-riyadh-hot-base",
        tier="L2",
        title="Riyadh Arid Summer OOD — Unretrofitted Single-Glass",
        crop_name="cherry_tomato",
        hw_edition_key="agc2_cherry_tomato",
        weather_pack="riyadh_hot",
        episode_days=100,
        density_m2=4.5,
        crop_price_eur_unit=4.50,
        region_profile="riyadh",
        retrofit=HardwareRetrofitConfig(standalone=True, cover_material="single_glass", top_led_max_par=0.0),
        tariff=TariffConfig(elec_peak_eur_kwh=0.06, elec_valley_eur_kwh=0.04, heat_eur_kwh=0.03, grid_co2_kg_kwh=0.65),
    ),
    "L2-riyadh-hot-retrofit": TaskSpec(
        task_id="L2-riyadh-hot-retrofit",
        tier="L2",
        title="Riyadh Arid Summer OOD — High-Eff Pad&Fan + 70% Ext-Shade Retrofit",
        crop_name="cherry_tomato",
        hw_edition_key="agc2_cherry_tomato",
        weather_pack="riyadh_hot",
        episode_days=100,
        density_m2=4.5,
        crop_price_eur_unit=4.50,
        region_profile="riyadh",
        retrofit=HardwareRetrofitConfig(
            standalone=True, cover_material="pc_sheet", ext_shade_pct=70.0,
            whitewash_pct=20.0, pad_fan_spec="high", haf_fan_spec="high", top_led_max_par=0.0,
        ),
        tariff=TariffConfig(elec_peak_eur_kwh=0.06, elec_valley_eur_kwh=0.04, heat_eur_kwh=0.03, grid_co2_kg_kwh=0.65),
    ),

    # ---------------- L3: Dynamic Tariff, Safety & Sensor Fault Robustness ----------------
    "L3-dynamic-tariff-safety": TaskSpec(
        task_id="L3-dynamic-tariff-safety",
        tier="L3",
        title="Volatile Peak-Valley Tariff + Strict Condensation/Heat Safety",
        crop_name="dwarf_tomato",
        hw_edition_key="agc4_dwarf_tomato",
        weather_pack="agc4_bleiswijk",
        episode_days=75,
        density_m2=28.0,
        crop_price_eur_unit=3.20,
        yield_is_per_head_or_pot=True,
        region_profile="wageningen",
        retrofit=HardwareRetrofitConfig(standalone=True, top_led_max_par=200.0, top_led_efficacy=3.2),
        tariff=TariffConfig(elec_peak_eur_kwh=0.36, elec_valley_eur_kwh=0.06, heat_eur_kwh=0.09, dynamic_peak_mult=2.0),
        safety_weight=0.25,
    ),
    "L3-sensor-fault-robust": TaskSpec(
        task_id="L3-sensor-fault-robust",
        tier="L3",
        title="Sensor Dropout (5%) & Calibration Drift (+1.5C) Robustness",
        crop_name="lettuce",
        hw_edition_key="agc3_lettuce",
        weather_pack="agc3_winter_bleiswijk",
        episode_days=42,
        density_m2=25.0,
        crop_price_eur_unit=2.60,
        yield_is_per_head_or_pot=True,
        region_profile="wageningen",
        retrofit=HardwareRetrofitConfig(standalone=True, top_led_max_par=270.0, top_led_efficacy=3.0),
        safety_weight=0.15,
        sensor_fault_prob=0.05,
        sensor_drift_c=1.5,
    ),
}


def list_tasks(tier: str | None = None) -> list[str]:
    if tier is None:
        return list(TASKS.keys())
    return [k for k, v in TASKS.items() if v.tier == tier]
