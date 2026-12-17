from dataclasses import replace
import pytest
from tools.agc_engine_check import chamber, compare
from tools.agc_rolling import plan, DATA
from tools.agc_daily_dose import reconstruct, MAX_STEP
from tools.benchmark_four_editions import agc2_interval_dose, fill_short_gaps
from greenhouse_digital_twin.physics.agc_time import coverage, slot


def test_agc2_dose_conserves_hourly_total():
    assert sum(agc2_interval_dose('0.012') for _ in range(12)) == pytest.approx(.012)
    assert all(agc2_interval_dose(v)==0 for v in ('NaN',None,-1))


def test_gap_policy_and_serial_time():
    rows=chamber(25)
    samples=[rows[0],rows[3],rows[11]]
    assert coverage(r.ts for r in samples)['missing_steps']==9
    filled=fill_short_gaps(samples)
    assert [r.imputed for r in filled]==[False,True,True,False,False]
    assert slot('d45292.000')==slot(rows[0].ts)
    assert slot(rows[11].ts)-slot(rows[0].ts)==11
    assert filled[1].co2_air is None and filled[1].co2_dose==0


def test_daily_budget_priority_and_cap():
    rows=chamber(2)
    rows[1]=replace(rows[1],led=1)
    key=slot(rows[0].ts)//288
    out=reconstruct(rows,{key:MAX_STEP*2})
    assert out[1].co2_dose==MAX_STEP
    assert sum(r.co2_dose for r in out)==pytest.approx(MAX_STEP*2)
    assert all(0<=r.co2_dose<=MAX_STEP for r in out)
    assert rows[1].co2_dose==0


def test_forecast_never_reads_future_controls_or_room():
    hist=chamber(25)*24
    f=replace(hist[0],t_air=85,co2_dose=1,heat_sp=50,density=88,t_out=42)
    assert next(plan(hist,[f],False))==hist[0]
    assert next(plan(hist,[f],True))==replace(hist[0],t_out=42)


@pytest.mark.parametrize('key,n',[('agc1',2),('agc2',4.5),('agc3_exp1',25),('agc4',48)])
def test_python_chamber_agreement(key,n):
    assert len(compare(*DATA[key][:2],n))==12

def test_raw_agc2_meter_consistency_if_available():
    import csv
    from tools.agc_rolling import ROOT
    root=ROOT / "agc_editions_1_2_3/agc2_2019/extracted"
    if not root.exists():
        pytest.skip("local competition dataset unavailable")
    paths=list(root.glob("*/Resources.csv"))
    assert len(paths)==6
    for path in paths:
        with path.open(encoding="utf-8-sig") as f:
            target=sum(max(0,float(r["CO2_cons"])) for r in csv.DictReader(f))
        with path.with_name("GreenhouseClimate.csv").open(encoding="utf-8-sig") as f:
            actual=sum(agc2_interval_dose(r["co2_dos"]) for r in csv.DictReader(f))
        assert actual==pytest.approx(target,rel=.001), path


def test_python_js_chamber_agreement():
    import json, shutil, subprocess
    from tools.agc_rolling import ROOT
    if not shutil.which("node"):
        pytest.skip("node unavailable")
    js_code = """
import {createInitialState,stepGreenhouse,wFromRh} from './docs/site/js/climate_crop_engine.js';
const [cropKey,densityPlantsM2]=JSON.parse(process.argv[1]);
let s=createInitialState(new Date('2024-01-01T00:00:00Z'),'wageningen',densityPlantsM2,cropKey);
Object.assign(s,{t:20,w:wFromRh(20,75),rh:75,co2:520,pipeTempC:20});
for(let i=0;i<12;i++){
  s=stepGreenhouse(s,{rad:0,parOut:0,tOut:12,rhOut:80,wind:1},
    {es:0,bs:0,led:0,ventLee:0,ventWind:0,heat:0,co2DoseRate:0,fogRate:0},300,
    {cropKey,densityPlantsM2},{standalone:false});
}
console.log(JSON.stringify([s.t,s.rh,s.co2]));
"""
    for key, n in [("agc1", 2), ("agc2", 4.5), ("agc3_exp1", 25), ("agc4", 48)]:
        hw, crop, _ = DATA[key]
        py_last = compare(hw, crop, n)[-1]
        js_last = json.loads(subprocess.check_output(["node", "--input-type=module", "-e", js_code, json.dumps([crop, n])], cwd=ROOT))
        assert abs(js_last[0] - py_last[0]) < 0.10, f"{key}: py={py_last[0]} js={js_last[0]}"
        assert abs(js_last[2] - py_last[2]) < 1.0, f"{key}: py={py_last[2]} js={js_last[2]}"


def test_lettuce_dynamic_dm_fraction_bounds():
    from greenhouse_digital_twin.crop.crop_models import LettuceCropModel
    low = LettuceCropModel()
    high = LettuceCropModel()
    for d in range(288 * 10):
        low.step(t_air_c=18.0, hd_gm3=3.0, co2_ppm=500.0, par_canopy_umol=90.0, density=25.0, growing_area_ratio=0.167, day_elapsed=d / 288.0)
        high.step(t_air_c=18.5, hd_gm3=6.0, co2_ppm=500.0, par_canopy_umol=160.0, density=25.0, growing_area_ratio=0.167, day_elapsed=d / 288.0)
    assert 0.034 <= low.dm_fraction < high.dm_fraction <= 0.052
