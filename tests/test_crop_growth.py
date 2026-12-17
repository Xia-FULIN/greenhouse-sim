from greenhouse_digital_twin.crop.growth_state import CropGrowthParameters, canopy_absorbed_ppfd_umol_m2_s, update_crop_state


def test_crop_state_changes_under_light_and_co2():
    biomass, lai, diagnostics = update_crop_state(0.1, 1.5, 500.0, 800.0, 300.0, CropGrowthParameters())
    assert biomass > 0.1
    assert lai > 0.0
    assert diagnostics["growth_rate_kg_m2_s"] > 0.0


def test_crop_state_is_bounded_without_observable_crop_state():
    biomass, lai, diagnostics = update_crop_state(None, None, 500.0, 800.0, 300.0, CropGrowthParameters())
    assert biomass is None
    assert lai is None
    assert diagnostics["growth_rate_kg_m2_s"] == 0.0


def test_canopy_absorbed_ppfd_is_bounded_and_increases_with_lai():
    assert canopy_absorbed_ppfd_umol_m2_s(500.0, 0.0) == 0.0
    one = canopy_absorbed_ppfd_umol_m2_s(500.0, 1.0)
    two = canopy_absorbed_ppfd_umol_m2_s(500.0, 2.0)
    assert 0.0 < one < 500.0
    assert one < two < 500.0
