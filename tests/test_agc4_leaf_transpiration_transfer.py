from dataclasses import asdict
from datetime import datetime
from math import isclose
from types import SimpleNamespace

from greenhouse_digital_twin.crop.crop_models import DwarfTomatoCropModel
from tools.agc4_leaf_transpiration_transfer import (
    BEER, BOTH, LEAF, NATIVE, DwarfResearch, LeafCurve, effective_lai, fit_early,
)


def args(t=20.0, par=600.0, day=30.0):
    return dict(t_air_c=t, hd_gm3=3.0, co2_ppm=600, par_canopy_umol=par,
                density=42, growing_area_ratio=0.31, day_elapsed=day, dt_s=300)


def test_native_arm_exact_parity_and_independent_leaf_thermal_clock():
    stock = DwarfTomatoCropModel()
    research = DwarfResearch(NATIVE, None, None)
    for t in (7.0, 7.0, 11.0, 24.0, 28.0):
        assert asdict(research.step(**args(t))) == asdict(stock.step(**args(t)))
        assert research.gdd == stock.gdd
    assert research.leaf_gdd4 > research.gdd > 0
    research.reset()
    assert research.leaf_gdd4 == research.gdd == 0


def test_optics_shields_only_par_driven_water_not_dark_vpd_or_carbon():
    for par in (0.0, 600.0):
        native, optical = (
            DwarfResearch(m, None, None).step(**args(par=par)) for m in (NATIVE, BEER)
        )
        assert optical.lai == native.lai
        assert optical.co2_uptake_g_m2_s == native.co2_uptake_g_m2_s
        assert optical.yield_value == native.yield_value
        if par:
            assert 0 < optical.transpiration_g_m2_s < native.transpiration_g_m2_s
        else:
            assert isclose(optical.transpiration_g_m2_s, native.transpiration_g_m2_s)
    assert effective_lai(0) == 0
    assert isclose(effective_lai(1e-8), 1e-8, rel_tol=1e-8)
    assert 0 < effective_lai(2.0) < effective_lai(4.0) < 4.0


def test_leaf_replacement_scales_bench_once_and_does_not_replace_photosynthesis():
    curve = LeafCurve(0.015, 100, 0.008)
    p = args(par=0.0)
    native = DwarfResearch(NATIVE, None, None).step(**p)
    leaf = DwarfResearch(LEAF, curve, None).step(**p)
    comb = DwarfResearch(BOTH, curve, None).step(**p)
    assert leaf.lai == comb.lai == 42 * curve.initial_m2_plant
    assert isclose(leaf.transpiration_g_m2_s / native.transpiration_g_m2_s,
                   leaf.lai / native.lai)
    assert leaf.co2_uptake_g_m2_s == comb.co2_uptake_g_m2_s == native.co2_uptake_g_m2_s
    assert leaf.yield_value == comb.yield_value == native.yield_value


def test_fit_uses_early_ec6_only_and_never_held_leaf_target():
    date = ("2023-09-04", "2023-09-18", "2023-09-29", "2023-11-09")
    times = [datetime.fromisoformat(d) for d in date]
    climate = [SimpleNamespace(t_air=24.0)] * 4
    exemplar = LeafCurve(0.0035, 0.08, 12.0)
    g_per_row = 20.0 * 300 / 86400

    def rows(held):
        return [
            dict(date=d, EC=ec, n=6, leaf_cm2_per_plant_mean=a)
            for j, d in enumerate(date)
            for ec, a in ([("not assigned", 35.0)] if j == 0 else
                          [("EC6", exemplar(j * g_per_row) * 10000.0 if j < 3 else held),
                           ("EC3", held)])
        ]

    model1, _, fit1, oracle1 = fit_early(rows(3), times, climate)
    model2, _, fit2, oracle2 = fit_early(rows(30000), times, climate)
    assert fit1 == fit2
    assert model1 == model2
    assert oracle1 != oracle2
    assert isclose(model1(2 * g_per_row), exemplar(2 * g_per_row))
