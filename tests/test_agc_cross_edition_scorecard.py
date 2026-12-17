import pytest
from tools.agc_cross_edition_scorecard import ah, relative, fit_reference, predictions, historical_rolling


def row(**overrides):
    return {
        "ts": "2022-05-02 11:00", "t_act": 22.0, "rh_act": 76.0,
        "t_sim": 21.0, "rh_sim": 75.0, "t_cl": 20.5, "rh_cl": 79.0,
        "t_out": 17.0, "rh_out": 65.0, "par_out": 300.0,
        "vl_act": 10.0, "pipe": 0.0, "se": 0.0, "sb": 0.0, **overrides,
    }


def test_reference_model_does_not_consume_scored_indoor_truth():
    fitted = fit_reference([row(t_act=23) for _ in range(100)])
    original = predictions(row(), fitted)
    changed = predictions(row(t_act=31, rh_act=92), fitted)
    assert original == changed
    t, rh, vapor = original["bounded_reference_residual"]
    assert 0 <= rh <= 100 and vapor <= ah(t, 100)
    assert abs(t - row()["t_sim"]) <= 2
    assert relative(20, ah(20, 76)) == pytest.approx(76)


def test_archive_pairs_and_exclusion_apply_to_all_competitors(tmp_path):
    p = tmp_path / "archive.csv"
    p.write_text(
        "team,h,actual,persistence,previous_day,model,oracle_weather\n"
        "KEEP,1,10,11,14,11,99\n"
        "exclude,1,10,99,100,100,100\n",
        encoding="utf-8",
    )
    out = historical_rolling(p, {"exclude"}, {"keep", "exclude"})["1"]
    assert out["origins"] == out["teams"] == 1
    assert out["T_rmse_equal_teams"]["equal_blend"] == 2.5
    assert out["T_rmse_equal_teams"]["half_physics_half_naive_blend"] == 1.75
    assert out["T_rmse_equal_teams"]["oracle_real_future_weather"] == 89

def test_forecast_driver_only_repeats_earlier_known_observations():
    from dataclasses import dataclass, replace
    from greenhouse_digital_twin.physics.agc_time import slot
    from tools.agc_four_physics_forecast import repeat_known_day, reset_strict_grid
    @dataclass(frozen=True)
    class Sample:
        ts: str
        t_air: float
        rh_air: float
        par_in: float
        co2_air: float
        imputed: bool
        density: float
        wind: float
    step = 44000 * 288
    rows = [Sample(f"d{(step+i)/288:.9f}",20+i,70,120,500,False,25+i,i) for i in range(288)]
    observed = rows[-1]
    forecast = list(repeat_known_day(rows,observed,steps=290))
    assert [r.wind for r in forecast] == list(range(288)) + [0,1]
    assert all(r.t_air == observed.t_air and r.rh_air == observed.rh_air and
               r.par_in is None and r.co2_air is None and r.imputed and r.density == observed.density
               for r in forecast)
    assert [slot(r.ts) for r in forecast] == list(range(step+288,step+578))
    cleaned, flagged = reset_strict_grid([*rows, replace(observed,wind=999)])
    assert flagged == 1 and observed not in cleaned
    with pytest.raises(ValueError, match="contiguous"):
        list(repeat_known_day(rows[:-1]+[rows[-2]],observed))
