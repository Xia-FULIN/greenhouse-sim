
import pytest

from greenhouse_digital_twin.data.agc_adapter import load_team_csv, load_weather_csv
from greenhouse_digital_twin.physics.agc_time import slot
from tools import benchmark_four_editions as benchmark


@pytest.mark.parametrize(
    ("header", "row", "error"),
    [
        ("time,a,a", "2024-01-01T00:00:00Z,1,2", "blank or duplicate"),
        ("time,a,b", "2024-01-01T00:00:00Z,1", "wrong number.*row 2"),
        ("time,a", "2024-01-01T00:00:00Z,1,2", "wrong number.*row 2"),
        ("time,a", "2024-01-01T00:00:00Z,text", "row 2 column 'a'"),
    ],
)
def test_agc_team_csv_rejects_malformed_rows_with_source_context(tmp_path, header, row, error):
    path = tmp_path / "ideas.csv"
    path.write_text(f"{header}\n{row}\n", encoding="utf-8")
    with pytest.raises(ValueError, match=error):
        list(load_team_csv(path))


def test_csv_real_blank_and_offset_remain_available(tmp_path):
    path = tmp_path / "ideas.csv"
    path.write_text("time,a,b\n2024-01-01T00:05:00+01:00,0,\n", encoding="utf-8")
    observation, = load_team_csv(path)
    assert observation.row_number == 2
    assert observation.values == {"a": 0.0, "b": None}
    assert observation.timestamp.isoformat() == "2023-12-31T23:05:00+00:00"


@pytest.mark.parametrize("temperature", ["", "nan", "inf", "bad"])
def test_canonical_weather_rejects_unusable_forcing(tmp_path, temperature):
    path = tmp_path / "weather.csv"
    path.write_text(
        "time,weather/air_temperature.outside,weather/relative_humidity.outside,"
        "weather/radiation_global,weather/wind_speed\n"
        f"2024-01-01T00:00:00Z,{temperature},60,20,2\n", encoding="utf-8"
    )
    with pytest.raises(ValueError, match="invalid weather value.*row 2.*air_temperature"):
        list(load_weather_csv(path))


def test_agc2_does_not_drop_post_gap_observations_against_stale_temperature(tmp_path, monkeypatch):
    root = tmp_path / "agc_editions_1_2_3" / "agc2_2019" / "extracted"
    weather = root / "Weather"
    team = root / "Reference"
    weather.mkdir(parents=True)
    team.mkdir()
    d0 = 43814.0
    ticks = (0, 1, 37, 38)
    days = [d0 + i / 288 for i in ticks]
    (weather / "Weather.csv").write_text(
        "%time,Tout,Rhout\n" + "".join(f"{v:.9f},12,80\n" for v in days), encoding="utf-8"
    )
    (team / "Production.csv").write_text("ProdA,ProdB\n1,2\n", encoding="utf-8")
    (team / "GreenhouseClimate.csv").write_text(
        "%time,Tair,Rhair\n" + "".join(
            f"{v:.9f},{t},70\n" for v, t in zip(days, (18, 34, 27, 27.2))
        ), encoding="utf-8"
    )
    monkeypatch.setattr(benchmark, "ROOT", tmp_path)
    rows, y_actual = benchmark.load_agc2()["Reference"]
    assert y_actual == 3
    assert [row.t_air for row in rows] == [18, 27, 27.2]
    assert [slot(row.ts) - slot(rows[0].ts) for row in rows] == [0, 37, 38]
    assert not any(row.imputed for row in rows)


def test_daily_energy_interpolation_never_restarts_after_a_missing_day():
    from tools.build_four_editions_web_data import _lookup_cum_energy

    cumulative = {44000: (10.0, 4.0), 44002: (14.0, 10.0)}
    assert _lookup_cum_energy("d44001.75", cumulative) == (10.0, 4.0)
    assert _lookup_cum_energy("d44002.0", cumulative) == (10.0, 4.0)
    assert _lookup_cum_energy("d44002.5", cumulative) == (12.0, 7.0)
    assert _lookup_cum_energy("d44003.0", cumulative) == (14.0, 10.0)
    assert _lookup_cum_energy("dinf", cumulative) is None


def test_web_builder_calibration_scores_the_feasible_baseline(monkeypatch):
    from tools import build_four_editions_web_data as builder

    scored_pipe = []
    initial = builder.MicroclimateParams()
    target = initial.u_cov * 1.20

    def fake_sim_core(rows, hw, crop, params, *args):
        scored_pipe.append(params.k_pipe_low)
        # The infeasible low-pipe setup looks better than every admissible
        # candidate. The best admissible candidate still improves on its own baseline.
        loss = 0.1 if params.k_pipe_low != 2.0 else 10.0 + abs(params.u_cov - target)
        return {"t": loss, "rh": 0.0}, {}, [], 0.0

    monkeypatch.setattr(builder, "_sim_core", fake_sim_core)
    params, *_ = builder.calibrate_edition_on_reference([], 0.0, "agc3_lettuce", "lettuce", False)
    assert set(scored_pipe) == {2.0}
    assert params.u_cov == pytest.approx(target)
