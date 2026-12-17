from datetime import datetime, timezone

from greenhouse_digital_twin.climate.physics import ClimateParameters, crop_transpiration_kg_m2_s
from greenhouse_digital_twin.data.schema import GreenhouseState


def test_dry_root_zone_reduces_transpiration():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    wet = GreenhouseState(timestamp, 25, 0.01, 500, 300, root_zone_water_fraction=0.30, canopy_lai=1.0)
    dry = GreenhouseState(timestamp, 25, 0.01, 500, 300, root_zone_water_fraction=0.03, canopy_lai=1.0)
    assert crop_transpiration_kg_m2_s(dry, ClimateParameters()) < crop_transpiration_kg_m2_s(wet, ClimateParameters())
