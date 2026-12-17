"""Regression coverage for the shipped JavaScript simulation engine."""
import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
IMPORTS = """
import assert from 'node:assert/strict';
import {CROPS, REGIONS, SIM_STEP_S, STRATEGIES, resolveGreenhouseLayout,
  runFullSimulation, initializeScenario, simulationInputAt, simulateTransition,
  stepGreenhouse, harvestCurrentCrop, wFromRh, rhFromW, satPa}
  from './docs/site/js/climate_crop_engine.js';
const dt = SIM_STEP_S;
const date = '2025-05-10';
const start = Date.parse(date + 'T00:00:00Z');
const action = {heat:0, es:0, bs:0, led:0, ventLee:0, ventWind:0, co2DoseRate:0, fogRate:0};
const strategy = STRATEGIES.balanced;
"""


def node(body):
    if not shutil.which("node"):
        pytest.skip("Node.js is required for the browser simulation checks")
    result = subprocess.run(
        ["node", "--input-type=module", "-e", IMPORTS + body],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_layout_uses_same_dimensions_in_engine_and_scene_and_never_exceeds_width():
    node("""
const axes = ['', 'inGw', 'inBenches', 'inBw', 'inBl'];
for (let i = 0; i < 3000; ++i) {
  const g = resolveGreenhouseLayout({widthM:6 + (i*0.13734)%18, lengthM:8+(i*0.30241)%22,
    benchCount:1+i%14, benchWidthM:1+(i*0.02351)%1.4, benchLengthM:3.5+(i*0.17317)%29,
    ledCount:i%36, spans:1+i%6}, axes[i%axes.length]);
  assert(g.benchCount*g.benchWidthM + (g.benchCount-1)*.50+1.10 <= g.widthM+1e-8, JSON.stringify(g));
  assert(g.benchLengthM + 1.60 <= g.lengthM+1e-8);
  assert.equal(g.floorAreaM2, +(g.widthM*g.lengthM).toFixed(1));
  assert(Math.abs(g.benchAreaRatio - g.benchCount*g.benchWidthM*g.benchLengthM/(g.widthM*g.lengthM)) < 1e-12);
  assert(g.widthM / g.spans >= 3 && g.widthM / g.spans <= 6.4 + 1e-8);
  assert(g.ledCount <= g.maxLedCount);
  assert.equal(g.ledRows === 0, g.ledCount === 0);
}
""")


def test_daylight_seed_survives_first_step_and_boundary_uses_the_right_interval():
    node("""
const opts={cropKey:'dwarf_tomato'};
const initial=initializeScenario('wageningen',date,opts);
let weather={tOut:20,rhOut:80,wind:1,rad:100,parOut:200};
let next=stepGreenhouse(initial,weather,action,dt,opts);
assert.equal(next.prevDaylightSumMol,9);
const before = {...initial,elapsedHours:31-dt/3600,lastDliResetDay:1,
  daylightSumMol:2.5,prevDaylightSumMol:8};
next=stepGreenhouse(before,weather,action,dt,opts);
assert.equal(next.elapsedHours,31);
assert.equal(next.daylightSumMol,0);
assert(Math.abs(next.prevDaylightSumMol - (2.5+0.48*200*dt*1e-6)) < 1e-10);
const after=stepGreenhouse(next,weather,action,dt,opts);
assert.equal(after.prevDaylightSumMol,next.prevDaylightSumMol);
assert(after.daylightSumMol>0);
""")


def test_low_ventilation_does_not_drop_a_fraction_of_water_sources():
    node("""
const opts={cropKey:'dwarf_tomato'};
const state={...initializeScenario('wageningen',date,opts),t:20,tMass:20,rh:30,w:wFromRh(20,30)};
const weather={tOut:20,rhOut:30,wind:1,rad:0,parOut:0,cloud:1};
const extraFog=0.01;
const a=stepGreenhouse(state,weather,action,dt,opts,{leakageM3M2H:.2});
const b=stepGreenhouse(state,weather,{...action,fogRate:extraFog/1000},dt,opts,{leakageM3M2H:.2});
const ah=s=>satPa(s.t)*2.16679/(s.t+273.15)*s.rh/100;
const flow=.2/3600, height=4.2;
const expected=extraFog*(-Math.expm1(-flow*dt/height))/flow;
assert(Math.abs((ah(b)-ah(a))-expected)<1e-9, `actual ${ah(b)-ah(a)} expected ${expected}`);
""")


def test_invalid_dates_and_non_finite_run_windows_are_rejected():
    node("""
for (const date of ['2025-02-29','2025-04-31','not a date',''])
  assert.throws(()=>initializeScenario('wageningen',date),RangeError);
assert.equal(initializeScenario('wageningen','2024-02-29').elapsedHours,0);
for (const duration of [-1,NaN,Infinity])
  assert.throws(()=>runFullSimulation('wageningen',date,duration,strategy),RangeError);
for (const at of [NaN,Infinity,-1])
  assert.throws(()=>runFullSimulation('wageningen',date,1,strategy,{},{},at),RangeError);
const zero=runFullSimulation('wageningen',date,0,strategy);
assert.deepEqual(zero.history.hours,[0]);
const partial=runFullSimulation('wageningen',date,1,strategy,{},{},(dt+dt*.9)/3600);
assert.equal(partial.finalState.elapsedHours,dt/3600);
for (const step of [0,-1,NaN,Infinity])
  assert.throws(()=>stepGreenhouse({}, {}, {}, step),RangeError);
""")


def test_cleared_greenhouse_does_not_report_wet_leaf_layers_or_stale_canopy():
    node("""
const opts={cropKey:'lettuce',harvestMode:'once',harvestDay:60};
const base=runFullSimulation('wageningen',date,1,strategy,opts).finalState;
const state=harvestCurrentCrop({...base,fluxes:{...base.fluxes,leafWet:true,trGm2h:3,grossPhotGm2h:2,canopyLayers:base.fluxes.canopyLayers.map(l=>({...l,wet:true}))}},'once');
assert(state.cropCleared);
assert.equal(state.fluxes.leafWet,false);
assert.equal(state.fluxes.trGm2h,0);
assert(state.fluxes.canopyLayers.every(l=>!l.wet));
const next=stepGreenhouse({...state,rh:100}, {tOut:13,rhOut:100,wind:1,rad:0,parOut:0,cloud:.9},action,dt,opts);
assert.equal(next.lai,0);
assert.equal(next.fluxes.leafWet,false);
assert(next.fluxes.canopyLayers.every(l=>!l.wet && l.trGm2h===0 && l.grossPhotGm2h===0));
""")


def test_worker_reports_invalid_requests_and_can_run_after_an_error():
    node("""
const messages=[];
globalThis.self={postMessage: x=>messages.push(x)};
await import('./docs/site/js/greenhouse_sim_worker.js');
self.onmessage({data:null});
assert.match(messages[0].error,/invalid simulation worker request/i);
self.onmessage({data:{runs:[{}]}});
assert.match(messages[1].error,/invalid simulation worker request/i);
self.onmessage({data:{runs:[['wageningen',date,0,strategy]],summaries:true}});
assert.equal(messages[2].response.length,1);
assert.equal(messages[2].response[0].heatMjM2,0);
""")


def test_extreme_weather_and_equipment_matrix_stays_finite_and_bounded():
    node("""
const modes=['auto','sunny','overcast','rainy','snowy','windy','foggy'];
const devices=[
  {ledMaxPar:0, leakageM3M2H:.2},
  {growPipeSpec:'35',sideVentSpec:'large',dehumSpec:'high',arCoating:'double',whitewashPct:60},
  {forcedVentM3M2H:35,padFanSpec:'high',interLightPar:150,hafFanSpec:'high',extShadePct:75,coverMaterial:'pc_sheet'},
];
let n=0;
for (const region of Object.keys(REGIONS)) for (const cropKey of Object.keys(CROPS)) {
  for (const date of ['2025-01-15','2025-07-15']) for (const mode of modes) {
    const d=devices[n++ % devices.length];
    const options={cropKey, densitySchedule:[{day:1,density:CROPS[cropKey].defaultDensityPlan[0].density}]};
    const r=runFullSimulation(region,date,1,strategy,options,d,null,mode);
    const s=r.finalState;
    for (const k of ['t','tMass','rh','co2','w','par','yieldFreshKgM2','heatMjM2','ledKwhM2','equipKwhM2']) {
      assert(Number.isFinite(s[k]), `${region} ${cropKey} ${date} ${mode}: ${k}`);
    }
    assert.equal(s.elapsedHours,24);
    assert(s.rh>=0 && s.rh<=100 && s.w>=0 && s.yieldFreshKgM2>=0);
    assert(s.heatMjM2>=0 && s.ledKwhM2>=0 && s.equipKwhM2>=0);
    if (d.ledMaxPar===0) assert.equal(s.ledKwhM2,0);
    assert.equal(r.history.hours.at(-1),24);
    for (let i=1;i<r.history.hours.length;i++) assert(r.history.hours[i]>r.history.hours[i-1]);
  }
}
assert(n>=300);
""")


def test_offline_renderer_and_demo_assets_are_packaged():
    import json

    site = ROOT / "docs" / "site"
    paths = (
        "vendor/three.module.min.js", "vendor/OrbitControls.js", "vendor/GLTFLoader.js",
        "vendor/THREE-LICENSE.txt", "utils/BufferGeometryUtils.js",
        "vendor/outdoor_ibl_1k.hdr", "vendor/agc_weather_24h.json",
    )
    missing = [rel for rel in paths if not (site / rel).is_file()]
    assert not missing, f"Standalone web release is missing {missing}"
    with (site / "vendor/outdoor_ibl_1k.hdr").open("rb") as f:
        assert f.read(10).startswith(b"#?RADIANCE")
    with (site / "vendor/agc_weather_24h.json").open(encoding="utf-8-sig") as f:
        weather = json.load(f)
    assert weather
    assert all(len(case["pts"]) == 288 and all(len(point) == 4 for point in case["pts"])
               for case in weather.values())

