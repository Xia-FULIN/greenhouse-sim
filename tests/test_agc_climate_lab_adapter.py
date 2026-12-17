"""UI adapter boundaries; the physical model is unchanged."""
from tools.agc_climate_lab_server import simulate, validate
import pytest


@pytest.mark.parametrize('payload',[
    {'vent':101}, {'hours':float('nan')}, {'heat':True}, {'controlMode':'unknown'},
    {'controlMode':'setpoints','heatingTarget':26,'ventilationTarget':20},
])
def test_invalid_control_input_rejected(payload):
    with pytest.raises(ValueError):
        validate(payload)


def test_progress_records_are_the_final_trajectory_not_interpolated():
    records=[]
    result=simulate({'hours':1,'vent':57},progress=lambda point,heat,light:records.append(point))
    assert result['status']=='completed'
    assert records==result['points']
    assert [p['minute'] for p in records]==list(range(0,61,5))
    assert result['points'][-1]['actuators']['opening_pct']==pytest.approx(57,abs=1e-10)


def test_target_controller_changes_realized_heating_and_co2_commands():
    result=simulate({'hours':1,'controlMode':'setpoints','heatingTarget':23,
        'ventilationTarget':26,'co2Target':1000})
    assert result['status']=='completed'
    first=result['points'][1]['actuators']
    assert first['applied_request']>0
    assert first['co2_injection_request']>0
    assert first['opening_pct']==0
    assert result['model_status']=='experimental'
    assert result['promotion_status']=='hold'
