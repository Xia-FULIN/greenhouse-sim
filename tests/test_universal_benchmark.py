"""Tests for the modular Universal Microclimate Core + 4 Pluggable Crop Models."""

from greenhouse_digital_twin.crop.crop_models import (
    CherryTomatoCropModel,
    CucumberCropModel,
    DwarfTomatoCropModel,
    LettuceCropModel,
    create_crop_model,
)
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS,
    MicroclimateParams,
    StandardizedRow,
    UniversalMicroclimateSimulator,
)


def _make_synthetic_day(n_steps: int = 288, t_out: float = 12.0, rad_peak: float = 500.0) -> list[StandardizedRow]:
    rows = []
    for i in range(n_steps):
        hr = (i * 5.0 / 60.0) % 24.0
        rad = max(0.0, rad_peak * (1.0 - abs(hr - 12.0) / 6.0))
        par_out = rad * 2.05
        is_day = rad > 10.0
        rows.append(StandardizedRow(
            ts=f"2024-04-01 {int(hr):02d}:{int((hr % 1) * 60):02d}",
            t_air=20.5 if is_day else 17.5,
            rh_air=74.0,
            par_in=par_out * 0.4 + (0.0 if is_day else 100.0),
            co2_air=600.0,
            pipe_low=40.0 if not is_day else 0.0,
            pipe_grow=25.0 if not is_day else 0.0,
            en_scr=0.8 if not is_day else 0.0,
            blk_scr=0.0,
            vent_lee=0.25 if is_day else 0.02,
            vent_wind=0.05 if is_day else 0.0,
            led=0.5 if not is_day else 0.0,
            hd_sp=4.0,
            co2_dose=0.0005 if is_day else 0.0,
            density=30.0,
            t_out=t_out + (4.0 if is_day else -2.0),
            rh_out=78.0,
            rad=rad,
            par_out=par_out,
            wind=2.5,
            rain=0.0,
            heat_em=-30.0,
            heat_sp=20.0 if is_day else 17.5,
            vent_lee_sp=23.0,
            vent_wind_sp=24.5,
            min_lee_vent=2.0,
            min_pipe_temp=20.0,
            en_scr_sp=80.0 if not is_day else 0.0,
            blk_scr_sp=0.0,
            led_sp=50.0 if not is_day else 0.0,
        ))
    return rows


def test_all_four_crop_models_step_and_grow():
    for name in ("cucumber", "cherry_tomato", "lettuce", "dwarf_tomato"):
        crop = create_crop_model(name)
        last = None
        for step_idx in range(288 * 50):
            last = crop.step(
                t_air_c=20.5,
                hd_gm3=4.5,
                co2_ppm=650.0,
                par_canopy_umol=250.0,
                density=30.0,
                growing_area_ratio=0.35,
                day_elapsed=step_idx / 288.0,
                dt_s=300.0,
            )
        assert last is not None
        assert last.lai > 0.2
        assert last.transpiration_g_m2_s > 0.0
        assert last.co2_uptake_g_m2_s > 0.0
        assert last.yield_value > 0.0


def test_universal_simulator_decoupled_and_closed_loop_all_editions():
    rows = _make_synthetic_day(288 * 3)
    params = MicroclimateParams()
    mapping = [
        ("agc1_cucumber", "cucumber"),
        ("agc2_cherry_tomato", "cherry_tomato"),
        ("agc3_lettuce", "lettuce"),
        ("agc4_dwarf_tomato", "dwarf_tomato"),
    ]
    for hw_key, crop_name in mapping:
        hw = EDITION_HARDWARE_SPECS[hw_key]
        res_dec = UniversalMicroclimateSimulator(hw, create_crop_model(crop_name), params).run(rows, closed_loop=False)
        res_cl = UniversalMicroclimateSimulator(hw, create_crop_model(crop_name), params).run(rows, closed_loop=True)
        assert 0.0 <= res_dec["t_rmse"] < 15.0
        assert 0.0 <= res_cl["t_rmse"] < 15.0
        assert 0.0 <= res_dec["rh_rmse"] < 60.0
        assert "vl_rmse" in res_cl
