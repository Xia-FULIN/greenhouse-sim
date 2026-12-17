from dataclasses import fields, replace

import pytest

from greenhouse_digital_twin.physics.universal_microclimate import StandardizedRow
from tools.agc_measured_forcing_replay import (
    DEVICE_FEEDBACK, OUTSIDE, RECORDED_PROXIES, measured_forcing, scores,
)


def _row(tick=0, **kwargs):
    values = dict.fromkeys((f.name for f in fields(StandardizedRow)), 1.0)
    values.update(ts=f"d{tick/288:.9f}", imputed=False, t_air=22.0, rh_air=72.0,
                  co2_air=650.0, par_in=100.0, density=48.0)
    values.update(kwargs)
    return StandardizedRow(**values)


def test_forcing_accepts_feedback_but_target_labels_are_inert():
    origin = _row()
    next_row = _row(1, t_out=13.2, vent_lee=.42, rain=1, heat_sp=17.0,
                    min_pipe_temp=21, led=.75, density=60)
    mutated_target = replace(next_row, t_air=29, rh_air=66, co2_air=850, par_in=194)
    prepared = list(measured_forcing(origin, [next_row]))
    assert prepared == list(measured_forcing(origin, [mutated_target]))
    (r,) = prepared
    for key in OUTSIDE+DEVICE_FEEDBACK+RECORDED_PROXIES:
        assert getattr(r, key) == getattr(next_row, key)
    assert r.par_in is None and r.co2_air is None and r.imputed
    assert r.density == origin.density and r.min_pipe_temp == origin.min_pipe_temp
    assert r.t_air == origin.t_air and r.rh_air == origin.rh_air


def test_forcing_rejects_missing_five_minute_interval():
    with pytest.raises(ValueError, match="consecutive"):
        list(measured_forcing(_row(), [_row(2)]))


def test_scoring_uses_matched_indoor_truth_and_skips_invalid_co2():
    s = scores([dict(actual=(24,70,200), measured=(26,70,400),
                     repeat=(24,70,400), simple=(24,70,None))])
    assert s["measured"]["T_C"]["rmse"] == 2
    assert s["measured"]["AH_g_m3"]["rmse"] > 1
    assert "CO2_ppm" not in s["measured"]
    assert s["simple"]["RH_pp"]["rmse"] == 0

def test_recorded_density_opt_in_does_not_add_indoor_observations():
    origin = _row(density=90)
    future = [_row(1, density=60), _row(2, density=22.5)]
    shadow = [replace(r, t_air=33, rh_air=43, co2_air=900, par_in=870) for r in future]
    values = list(measured_forcing(origin, future, density_policy="recorded"))
    assert values == list(measured_forcing(origin, shadow, density_policy="recorded"))
    assert [r.density for r in values] == [60, 22.5]
    assert [r.density for r in measured_forcing(origin, future)] == [90, 90]
    from tools.agc_four_physics_forecast import repeat_known_day
    hist = [_row(i, density=60 if i < 0 else 90) for i in range(-287, 1)]
    assert [r.density for r in repeat_known_day(hist, origin, steps=2)] == [90, 90]


def test_recorded_density_rejects_invalid_input_and_policy():
    with pytest.raises(ValueError, match="Invalid recorded density"):
        list(measured_forcing(_row(), [_row(1, density=float("nan"))], density_policy="recorded"))
    with pytest.raises(ValueError, match="Unknown replay density policy"):
        list(measured_forcing(_row(), [_row(1)], density_policy="random"))


def test_agc3_density_joins_management_day_even_when_climate_row_is_missing(tmp_path, monkeypatch):
    from datetime import datetime
    from tools import benchmark_four_editions as benchmark

    team = tmp_path / "team"
    team.mkdir()
    (team / "GreenhouseClimate.xlsx").touch()
    before = datetime(2022, 5, 14, 23, 55)
    after = datetime(2022, 5, 15, 0, 5)
    much_later = datetime(2022, 5, 19, 0, 5)
    density = {"2022-05-12": 90, "2022-05-15": 60, "2022-05-17": 45}
    monkeypatch.setattr(benchmark, "_read_agc3_crop_info", lambda _: (350, density, None))

    def xlsx(path):
        if path.name == "Weather.xlsx":
            return [dict(Date=t,Tout=19,Rhout=65) for t in (before, after, much_later)]
        assert path.name == "GreenhouseClimate.xlsx"
        return [dict(Date=t,Tair=22,Rhair=70) for t in (before, after, much_later)]

    monkeypatch.setattr(benchmark, "_read_xlsx_dicts", xlsx)
    rows, _ = benchmark.load_agc3(tmp_path, align_clock=True)["team"]
    assert [r.density for r in rows] == [90, 60, 60, 45]
    assert rows[1].imputed and rows[1].ts == "2022-05-15 00:00"
    assert benchmark.agc3_density_lookup(density)("2022-05-11 23:55") == 25
