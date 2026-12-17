from greenhouse_digital_twin.climate.psychrometrics import absolute_humidity_g_m3, humidity_deficit_g_m3


def test_humidity_deficit_is_zero_at_saturation():
    saturated = absolute_humidity_g_m3(20.0, 0.0147)
    assert saturated > 0.0
    assert humidity_deficit_g_m3(20.0, 0.0147) < 0.2


def test_humidity_deficit_is_positive_for_dry_air():
    assert humidity_deficit_g_m3(20.0, 0.005) > 5.0
