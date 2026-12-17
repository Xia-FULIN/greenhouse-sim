import pytest

from tools.agc_rh_error_diagnosis import diagnose


def case():
    return {"actual": (20.0, 80.0, 500), "shifted_with_warmup": (22.0, 75.0, 500),
            "simple": (20.0, 80.0, None)}


def test_temperature_and_moisture_terms_add_on_signed_error():
    x=diagnose(case())
    assert x["rh_raw"] == pytest.approx(x["water_only"]+x["incremental_temperature"])
    assert x["water_only"] > 0
    assert x["incremental_temperature"] < 0
    assert x["rh_simple"] == 0


def test_display_clamp_requires_true_ah():
    r=case()
    r["shifted_with_warmup"]=(21.0,100.0,500)
    with pytest.raises(ValueError,match="Clipped"):
        diagnose(r)
    r["shifted_with_warmup_true_ah"]=19.0
    assert diagnose(r)["water_only"] > 15
