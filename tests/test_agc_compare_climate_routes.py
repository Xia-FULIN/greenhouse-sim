import pytest

from tools.agc_compare_climate_routes import compare


def _a(k):
    return {
        "actual": [24.0, 70.0], "base": [26.0, 66.0], "A": [25.0, 69.0],
        "persistence": [22.0, 75.0], "half": [23.0, 74.0],
        "yesterday": [24.0, 73.0], "target_rad": 360 if k[2] else 0,
    }


def test_compare_only_overlapping_future_holdout():
    keys = [("test", "team", 0), ("test", "team", 360)]
    a = {k: _a(k) for k in keys}
    b = {keys[1]: {"actual": a[keys[1]]["actual"], "B": [24.0, 70.0]}}
    j = compare(a, b)
    assert j["unified_all"]["test"]["bins"]["all"]["n"] == 2
    matched = j["paired_holdout"]["test"]["bins"]
    assert matched["all"]["n"] == 1
    assert "dark_at_target_lt_5Wm2" not in matched
    assert matched["all"]["scores"]["AH_g_m3"]["B"] == {"bias": 0.0, "rmse": 0.0}
    assert matched["all"]["scores"]["T_C"]["base"]["rmse"] == 2.0


def test_compare_rejects_missing_origin_and_truth_disagreement():
    k = ("test", "team", 360)
    with pytest.raises(ValueError, match="missing in A"):
        compare({}, {k: {"actual": [24.0, 70.0], "B": [25.0, 70.0]}})
    with pytest.raises(ValueError, match="Conflicting truth"):
        compare({k: _a(k)}, {k: {"actual": [24.0, 71.0], "B": [25.0, 70.0]}})
    with pytest.raises(ValueError, match="Baseline disagreement"):
        compare({k: _a(k)}, {k: {"actual": [24.0, 70.0], "B": [25.0, 70.0], "base": [24.0, 70.0]}})
