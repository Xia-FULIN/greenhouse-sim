"""Modular crop physiological & yield models for the 4 Autonomous Greenhouse Challenge crops.

Grounded in the 4 official MDPI Sensors papers:
1. CucumberCropModel     — AGC #1 (2018), Hemming et al., Sensors 2019 (High-wire cucumber, kg/m2)
2. CherryTomatoCropModel — AGC #2 (2019-20), Hemming et al., Sensors 2020 (High-wire cherry tomato, kg/m2)
3. LettuceCropModel      — AGC #3 (2022), Petropoulou et al., Sensors 2023 (Butterhead lettuce, g/head)
4. DwarfTomatoCropModel  — AGC #4 (2024), Maree et al., Sensors 2025 (Potted dwarf tomato F1 1284, g/pot)

Each crop model is strictly decoupled from the greenhouse microclimate core:
given canopy environment (T_air, HD, CO2, PAR_canopy, density, dt_s) and growing_area_ratio,
it returns (lai, transpiration_g_m2_s, co2_uptake_g_m2_s, yield_value).
"""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class CropStepOutput:
    lai: float
    transpiration_g_m2_s: float
    co2_uptake_g_m2_s: float
    yield_value: float  # kg/m2 (cucumber, cherry tomato), g/head (lettuce), g/pot (dwarf tomato)
    yield_unit: str


class BaseCropModel:
    """Common interface for pluggable crop models."""

    crop_name: str = "generic"
    yield_unit: str = "kg/m2"

    def reset(self) -> None:
        raise NotImplementedError

    def step(
        self,
        *,
        t_air_c: float,
        hd_gm3: float,
        co2_ppm: float,
        par_canopy_umol: float,
        density: float,
        growing_area_ratio: float,
        day_elapsed: float,
        dt_s: float = 300.0,
    ) -> CropStepOutput:
        raise NotImplementedError


class CucumberCropModel(BaseCropModel):
    """High-wire cucumber (AGC #1, 2018, ~114 days, continuous harvest kg/m2)."""

    crop_name = "cucumber"
    yield_unit = "kg/m2"

    def __init__(self, k_tr: float = 0.70, k_yield: float = 0.05337):
        self.k_tr = k_tr
        self.k_yield = k_yield
        self.reset()

    def reset(self) -> None:
        self.gdd = 0.0
        self.fruit_dm_g_m2 = 0.0

    def step(
        self,
        *,
        t_air_c: float,
        hd_gm3: float,
        co2_ppm: float,
        par_canopy_umol: float,
        density: float,
        growing_area_ratio: float,
        day_elapsed: float,
        dt_s: float = 300.0,
    ) -> CropStepOutput:
        self.gdd += max(0.0, t_air_c - 10.0) * (dt_s / 86400.0)
        # Rapid cucumber canopy expansion up to LAI ~ 4.0
        lai = min(4.2, 0.35 + 3.85 * (1.0 - math.exp(-day_elapsed / 26.0)))
        # High stomatal conductance & full-compartment transpiration
        m_tr = self.k_tr * lai * growing_area_ratio * (0.00095 * hd_gm3 + 0.000020 * par_canopy_umol)
        co2_upt = 0.00014 * lai * growing_area_ratio * par_canopy_umol / (par_canopy_umol + 300.0)

        light_int = 1.0 - math.exp(-0.75 * lai)
        f_light = (par_canopy_umol * light_int) / (par_canopy_umol * light_int + 240.0)
        f_co2 = co2_ppm / (co2_ppm + 380.0)
        f_temp = max(0.15, 1.0 - ((t_air_c - 22.8) / 10.5) ** 2)
        # Cucumber stomatal & fruit-set sensitivity to dry air (high HD > 5.0 g/m3)
        f_hd = max(0.30, 1.0 - max(0.0, hd_gm3 - 5.0) / 6.0)
        if self.gdd > 220.0:
            # Cucumber fresh fruit DM% ~ 3.8%
            self.fruit_dm_g_m2 += self.k_yield * f_light * f_co2 * f_temp * f_hd * (dt_s / 3600.0) * 100.0
        yield_kg_m2 = (self.fruit_dm_g_m2 / 0.038) / 1000.0
        return CropStepOutput(lai=lai, transpiration_g_m2_s=m_tr, co2_uptake_g_m2_s=co2_upt, yield_value=yield_kg_m2, yield_unit=self.yield_unit)


class CherryTomatoCropModel(BaseCropModel):
    """High-wire cherry tomato (AGC #2, 2019-2020, ~165 days, continuous truss harvest kg/m2)."""

    crop_name = "cherry_tomato"
    yield_unit = "kg/m2"

    def __init__(self, k_tr: float = 1.00, k_yield: float = 0.01375):
        self.k_tr = k_tr
        self.k_yield = k_yield
        self.reset()

    def reset(self) -> None:
        self.gdd = 0.0
        self.fruit_dm_g_m2 = 0.0

    def step(
        self,
        *,
        t_air_c: float,
        hd_gm3: float,
        co2_ppm: float,
        par_canopy_umol: float,
        density: float,
        growing_area_ratio: float,
        day_elapsed: float,
        dt_s: float = 300.0,
    ) -> CropStepOutput:
        self.gdd += max(0.0, t_air_c - 10.0) * (dt_s / 86400.0)
        # Stem density (AGC #2 CropParameters stem_dens 2.6 -> 8 stems/m2) scales canopy LAI
        dens_mult = max(0.6, min(1.5, (max(1.0, density) / 4.5) ** 0.35))
        lai = min(4.2, (0.35 + 3.35 * (1.0 - math.exp(-day_elapsed / 38.0))) * dens_mult)
        m_tr = self.k_tr * lai * growing_area_ratio * (0.00088 * hd_gm3 + 0.000018 * par_canopy_umol)
        co2_upt = 0.00012 * lai * growing_area_ratio * par_canopy_umol / (par_canopy_umol + 280.0)

        light_int = 1.0 - math.exp(-0.70 * lai)
        f_light = (par_canopy_umol * light_int) / (par_canopy_umol * light_int + 220.0)
        f_co2 = co2_ppm / (co2_ppm + 220.0)
        f_temp = max(0.15, 1.0 - ((t_air_c - 22.0) / 11.5) ** 2)
        # Indeterminate cherry tomato truss ripening & fruit sink strength increases with thermal time (Heuvelink TOMSIM)
        f_sink = max(0.75, min(1.25, max(1.0, t_air_c - 10.0) / 11.5)) ** 0.35
        if self.gdd > 420.0:
            # High-Brix cherry tomato DM% ~ 8.2%
            self.fruit_dm_g_m2 += self.k_yield * f_light * f_co2 * f_temp * f_sink * (dt_s / 3600.0) * 100.0
        yield_kg_m2 = (self.fruit_dm_g_m2 / 0.082) / 1000.0
        return CropStepOutput(lai=lai, transpiration_g_m2_s=m_tr, co2_uptake_g_m2_s=co2_upt, yield_value=yield_kg_m2, yield_unit=self.yield_unit)


class LettuceCropModel(BaseCropModel):
    """Van Henten (1994) 2-state butterhead lettuce model + hydroponic water-surface evaporation.

    States per head:
    - x_ns: non-structural dry weight (assimilates / sugars) [g/head]
    - x_s : structural dry weight (leaves / cell wall) [g/head]
    """

    crop_name = "lettuce"
    yield_unit = "g/head"

    def __init__(self, k_tr: float = 1.20, k_yield: float = 0.08384, k_water_evap: float = 0.00055):
        self.k_tr = k_tr
        self.k_yield = k_yield
        self.k_water_evap = k_water_evap
        self.reset()

    def reset(self) -> None:
        self.gdd = 0.0
        # Transplant ~ 3.2 g FW at 5% DM -> 0.16 g DM/head (25% non-structural, 75% structural)
        self.x_ns = 0.04
        self.x_s = 0.12
        self._env_steps = 0
        self._par_sum = 0.0
        self._hd_sum = 0.0
        self._t_sum = 0.0
        self.dm_fraction = 0.040

    def step(
        self,
        *,
        t_air_c: float,
        hd_gm3: float,
        co2_ppm: float,
        par_canopy_umol: float,
        density: float,
        growing_area_ratio: float,
        day_elapsed: float,
        dt_s: float = 300.0,
    ) -> CropStepOutput:
        self.gdd += max(0.0, t_air_c - 4.0) * (dt_s / 86400.0)
        dens = max(12.0, min(90.0, density if density > 0 else 25.0))

        # Van Henten (1994) specific leaf area (c_lar ~ 0.075 m2/g structural DM)
        # Canopy LAI over the growing area = projected leaf area per head * density
        lai_eff = min(3.8, max(0.05, 0.068 * self.x_s * dens))
        light_int = 1.0 - math.exp(-0.68 * lai_eff)

        # Transpiration = canopy stomatal transpiration + open hydroponic trough/gully water evaporation
        m_tr_crop = self.k_tr * lai_eff * growing_area_ratio * (0.00080 * hd_gm3 + 0.000016 * par_canopy_umol)
        m_evap_hydro = self.k_water_evap * max(0.25, 1.0 - 0.6 * light_int) * hd_gm3
        m_tr = m_tr_crop + m_evap_hydro

        # Van Henten (1994): canopy PAR half-saturation ~450 umol/m2/s & C3 CO2 half-saturation ~200 ppm
        f_light = light_int * (par_canopy_umol / (par_canopy_umol + 450.0))
        f_co2 = co2_ppm / (co2_ppm + 200.0)
        # Lettuce optimal photosynthesis ~18-22 C; heat stress above 26 C
        f_temp_p = max(0.20, 1.0 - ((t_air_c - 20.5) / 12.5) ** 2)
        dt_h = dt_s / 3600.0
        # Per-head assimilate supply scales inversely with plant density (shared light on 1 m2)
        p_gross_head = self.k_yield * f_light * f_co2 * f_temp_p * (25.0 / dens) * dt_h

        # Maintenance respiration (Q10 = 2 around 20 C, Van Henten 1994)
        q10 = 2.0 ** ((t_air_c - 20.0) / 10.0)
        r_maint = 0.00062 * self.x_s * q10 * dt_h

        # Structural growth rate r_gr converts x_ns -> x_s (conversion efficiency 0.80)
        r_gr_max = 0.020 * q10 * dt_h
        r_gr = r_gr_max * (self.x_ns / max(1e-6, self.x_ns + 0.35 * self.x_s)) * self.x_s
        r_gr = min(r_gr, max(0.0, self.x_ns * 0.65))

        self.x_ns = max(0.005, self.x_ns + p_gross_head - r_maint - r_gr / 0.80)
        self.x_s = max(0.05, self.x_s + r_gr)

        # Dynamic dry-matter fraction (DM%): increases with cumulative light (PAR) & air dryness (HD),
        # decreases slightly at warmer temperatures due to faster cell water expansion (grounded in AGC #3 864-plant audit).
        self._env_steps += 1
        self._par_sum += max(0.0, par_canopy_umol)
        self._hd_sum += max(0.0, hd_gm3)
        self._t_sum += t_air_c
        mean_par = self._par_sum / self._env_steps
        mean_hd = self._hd_sum / self._env_steps
        mean_t = self._t_sum / self._env_steps
        # Saturating light response (plateaus above ~155 umol/m2/s as seen in summer Exp2) +
        # mild HD concentration & warm-temperature cell-water expansion
        par_eff = min(155.0, mean_par)
        self.dm_fraction = max(
            0.034,
            min(0.052, 0.031 + 0.000055 * par_eff + 0.0007 * max(0.0, mean_hd - 4.0) - 0.0008 * max(0.0, mean_t - 18.0)),
        )

        co2_upt = 0.00010 * lai_eff * growing_area_ratio * par_canopy_umol / (par_canopy_umol + 220.0)
        fw_head_g = (self.x_s + self.x_ns) / self.dm_fraction
        return CropStepOutput(lai=lai_eff, transpiration_g_m2_s=m_tr, co2_uptake_g_m2_s=co2_upt, yield_value=fw_head_g, yield_unit=self.yield_unit)


class DwarfTomatoCropModel(BaseCropModel):
    """Potted dwarf tomato F1 1284 (AGC #4, 2024, 70-80 days, dynamic spacing, red fruit g/pot)."""

    crop_name = "dwarf_tomato"
    yield_unit = "g/pot"

    def __init__(self, k_tr: float = 2.60, k_yield: float = 0.06476):
        # k_tr=2.94 * growing_area_ratio(0.31) == 0.9125 (exact AGC #4 calibrated baseline!)
        self.k_tr = k_tr
        self.k_yield = k_yield
        self.reset()

    def reset(self) -> None:
        self.gdd = 0.0
        self.fruit_dm_g_pot = 0.0

    def step(
        self,
        *,
        t_air_c: float,
        hd_gm3: float,
        co2_ppm: float,
        par_canopy_umol: float,
        density: float,
        growing_area_ratio: float,
        day_elapsed: float,
        dt_s: float = 300.0,
    ) -> CropStepOutput:
        dens = max(14.0, min(60.0, density if density > 0 else 42.0))
        day_frac = min(1.0, day_elapsed / 48.0)
        lai = (0.35 + 2.45 * (day_frac ** 0.75)) * ((dens / 42.0) ** 0.45)
        m_tr = self.k_tr * lai * growing_area_ratio * (0.00075 * hd_gm3 + 0.000016 * par_canopy_umol)
        co2_upt = 0.00010 * lai * par_canopy_umol / (par_canopy_umol + 260.0)

        lai_crop = (0.40 + 2.8 * (day_frac ** 0.72)) * ((dens / 36.0) ** 0.55)
        light_int = 1.0 - math.exp(-0.72 * lai_crop)
        f_light = (par_canopy_umol * light_int) / (par_canopy_umol * light_int + 180.0)
        f_co2 = co2_ppm / (co2_ppm + 420.0)
        f_temp = max(0.20, 1.0 - ((t_air_c - 21.5) / 12.0) ** 2)
        self.gdd += max(0.0, t_air_c - 10.0) * (dt_s / 86400.0)
        if self.gdd > 165.0:
            self.fruit_dm_g_pot += (self.k_yield * f_light * f_co2 * f_temp * (dt_s / 3600.0)) / ((dens / 30.0) ** 0.55)

        ripen_frac = max(0.0, min(0.96, 1.0 / (1.0 + math.exp(-(self.gdd - 620.0) / 65.0))))
        fw_red_pot = (self.fruit_dm_g_pot / 0.068) * ripen_frac
        return CropStepOutput(lai=lai, transpiration_g_m2_s=m_tr, co2_uptake_g_m2_s=co2_upt, yield_value=fw_red_pot, yield_unit=self.yield_unit)


def create_crop_model(crop_name: str, **kwargs) -> BaseCropModel:
    registry = {
        "cucumber": CucumberCropModel,
        "cherry_tomato": CherryTomatoCropModel,
        "lettuce": LettuceCropModel,
        "dwarf_tomato": DwarfTomatoCropModel,
    }
    cls = registry.get(crop_name.lower())
    if cls is None:
        raise ValueError(f"Unknown crop model: {crop_name}. Available: {sorted(registry)}")
    return cls(**kwargs)
