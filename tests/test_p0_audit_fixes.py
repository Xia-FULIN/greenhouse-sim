"""Regression tests verifying every P0 & P1 audit fix in climate_crop_engine.js."""
import json
import shutil
import subprocess
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _run_node(js_body: str):
    if not shutil.which("node"):
        pytest.skip("node unavailable")
    proc = subprocess.run(
        ["node", "--input-type=module", "-e", js_body],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout.strip())


def test_p0_weather_mode_consistency_live_vs_jump():
    """Live step-by-step and runFullSimulation (jump) must match under rainy weather."""
    out = _run_node("""
import { initializeScenario, simulationInputAt, simulateTransition, SIM_STEP_S, runFullSimulation, STRATEGIES } from './docs/site/js/climate_crop_engine.js';
const start = new Date('2025-03-15T00:00:00Z');
const cropOpts = { cropKey: 'dwarf_tomato', harvestMode: 'once', harvestDay: 60 };
let st = initializeScenario('wageningen', '2025-03-15', cropOpts);
let wLast;
for (let i = 0; i < 12 * 3600 / SIM_STEP_S; i++) {
  const input = simulationInputAt(st, 'wageningen', start.getTime(), 'rainy');
  wLast = input.weather;
  st = simulateTransition(input, STRATEGIES.balanced, cropOpts, {}).state;
}
const jump = runFullSimulation('wageningen', '2025-03-15', 60, STRATEGIES.balanced, cropOpts, {}, 12, 'rainy');
const sunny = runFullSimulation('wageningen', '2025-03-15', 10, STRATEGIES.balanced, cropOpts, {}, null, 'sunny');
const rainy = runFullSimulation('wageningen', '2025-03-15', 10, STRATEGIES.balanced, cropOpts, {}, null, 'rainy');
console.log(JSON.stringify({
  liveT: st.t, jumpT: jump.finalState.t,
  liveParOut: wLast.parOut, jumpParOut: jump.lastWth.parOut,
  sunnyHeat: sunny.summary.heatKwhM2, rainyHeat: rainy.summary.heatKwhM2,
}));
""")
    assert abs(out["liveT"] - out["jumpT"]) < 0.01
    assert abs(out["liveParOut"] - out["jumpParOut"]) < 0.5
    assert abs(out["sunnyHeat"] - out["rainyHeat"]) > 0.5


def test_p0_side_vent_and_pad_fan_conservation():
    """Side vents must work when roof vents=0; Pad & Fan must dilute CO2, update ventFlow, and never lower w."""
    out = _run_node("""
import { createInitialState, stepGreenhouse, wFromRh } from './docs/site/js/climate_crop_engine.js';
const start = new Date('2025-06-15T12:00:00Z');
const baseSt = Object.assign(createInitialState(start, 'beijing', 24, 'dwarf_tomato'), {
  t: 28, rh: 62, w: wFromRh(28, 62), co2: 900, lai: 2.0,
});
const wthDry = { rad: 900, parOut: 1845, tOut: 32, rhOut: 25, wind: 2.0, rainIntensity: 0 };
const actClosed = { heat: 0, ventLee: 0, ventWind: 0, es: 0, bs: 0, led: 0, co2DoseRate: 0, fogRate: 0 };
const rBase = stepGreenhouse(baseSt, wthDry, actClosed, 900, { cropKey: 'dwarf_tomato' }, {});
const rSide = stepGreenhouse(baseSt, wthDry, actClosed, 900, { cropKey: 'dwarf_tomato' }, { sideVentSpec: 'large' });
const rPad  = stepGreenhouse(baseSt, wthDry, actClosed, 900, { cropKey: 'dwarf_tomato' }, { padFanSpec: 'high' });
// Humid outdoor case (30C / 90% RH): adiabatic pad evaporation must NEVER reduce humidity ratio
const wthHumid = { rad: 500, parOut: 1025, tOut: 30, rhOut: 90, wind: 1.5, rainIntensity: 0 };
const humidSt = Object.assign(createInitialState(start, 'shanghai', 24, 'dwarf_tomato'), {
  t: 30, rh: 90, w: wFromRh(30, 90), co2: 900, lai: 0.0, harvestCount: 1,
});
const rPadHumid = stepGreenhouse(humidSt, wthHumid, actClosed, 900, { cropKey: 'dwarf_tomato', harvestMode: 'once' }, { padFanSpec: 'high' });
console.log(JSON.stringify({
  baseFlow: rBase.fluxes.ventFlowM3M2h, sideFlow: rSide.fluxes.ventFlowM3M2h, padFlow: rPad.fluxes.ventFlowM3M2h,
  baseCo2: rBase.co2, sideCo2: rSide.co2, padCo2: rPad.co2,
  baseT: rBase.t, padT: rPad.t,
  wOutHumid: wFromRh(30, 90), wAfterPadHumid: rPadHumid.w,
}));
""")
    assert out["sideFlow"] > out["baseFlow"] + 5.0
    assert out["sideCo2"] < out["baseCo2"] - 20.0
    assert out["padFlow"] > out["baseFlow"] + 30.0
    assert out["padCo2"] < out["baseCo2"] - 80.0
    assert out["padT"] < out["baseT"] - 0.8
    assert out["wAfterPadHumid"] >= out["wOutHumid"] - 1e-4


def test_p0_dli_and_trpar_consistent_with_whitewash_and_ext_shade():
    """Whitewash + exterior shade must reduce par, natural DLI, and trParPct together."""
    out = _run_node("""
import { createInitialState, stepGreenhouse } from './docs/site/js/climate_crop_engine.js';
const st = Object.assign(createInitialState(new Date('2025-06-15T12:00:00Z'), 'beijing', 24, 'dwarf_tomato'), { t: 27, daylightSumMol: 0 });
const wth = { rad: 900, parOut: 1800, tOut: 28, rhOut: 50, wind: 2.0, rainIntensity: 0 };
const act = { heat: 0, ventLee: 20, ventWind: 0, es: 0, bs: 0, led: 0, co2DoseRate: 0, fogRate: 0 };
const r0 = stepGreenhouse(st, wth, act, 900, { cropKey: 'dwarf_tomato' }, {});
const r1 = stepGreenhouse(st, wth, act, 900, { cropKey: 'dwarf_tomato' }, { whitewashPct: 40, extShadePct: 50 });
console.log(JSON.stringify({
  par0: r0.par, par1: r1.par,
  dli0: r0.daylightSumMol, dli1: r1.daylightSumMol,
  tr0: r0.fluxes.trParPct, tr1: r1.fluxes.trParPct,
}));
""")
    assert abs(out["par1"] / out["par0"] - 0.30) < 0.02
    assert abs(out["dli1"] / out["dli0"] - 0.30) < 0.02
    assert abs(out["tr1"] / out["tr0"] - 0.30) < 0.02


def test_p0_post_harvest_zeroing_and_highwire_density_and_elec_split():
    """Cleared once-harvest stops growth & canopy transpiration; cherry/cucumber respond to density; elec splits cleanly."""
    out = _run_node("""
import { createInitialState, stepGreenhouse, runFullSimulation, STRATEGIES } from './docs/site/js/climate_crop_engine.js';
const wth = { rad: 600, parOut: 1200, tOut: 20, rhOut: 65, wind: 2.0, rainIntensity: 0 };
const act = { heat: 0, ventLee: 15, ventWind: 0, es: 0, bs: 0, led: 0, co2DoseRate: 0, fogRate: 0 };
const clearedTom = Object.assign(createInitialState(new Date('2025-05-01T12:00:00Z'), 'wageningen', 24, 'dwarf_tomato'), {
  t: 22, harvestCount: 1, harvestedYieldKgM2: 6.5, onPlantFruitKgM2: 0, lai: 0,
});
const rCleared = stepGreenhouse(clearedTom, wth, act, 1800, { cropKey: 'dwarf_tomato', harvestMode: 'once', harvestDay: 50 }, {});
const ctLow = runFullSimulation('wageningen', '2025-03-15', 65, STRATEGIES.balanced, { cropKey: 'cherry_tomato', densityPlantsM2: 2 });
const ctHi  = runFullSimulation('wageningen', '2025-03-15', 65, STRATEGIES.balanced, { cropKey: 'cherry_tomato', densityPlantsM2: 8 });
const cucLow = runFullSimulation('wageningen', '2025-03-15', 45, STRATEGIES.balanced, { cropKey: 'cucumber', densityPlantsM2: 1 });
const cucHi  = runFullSimulation('wageningen', '2025-03-15', 45, STRATEGIES.balanced, { cropKey: 'cucumber', densityPlantsM2: 5 });
const elecSplit = runFullSimulation('wageningen', '2025-04-15', 10, STRATEGIES.balanced, { cropKey: 'dwarf_tomato' }, { ledMaxPar: 0, hafFanSpec: 'high' });
console.log(JSON.stringify({
  clearedYield: rCleared.yieldFreshKgM2, clearedLai: rCleared.lai, clearedTr: rCleared.fluxes.trGm2h,
  ctLowLai: ctLow.finalState.lai, ctHiLai: ctHi.finalState.lai,
  ctLowY: ctLow.summary.yieldKgM2, ctHiY: ctHi.summary.yieldKgM2,
  cucLowY: cucLow.summary.yieldKgM2, cucHiY: cucHi.summary.yieldKgM2,
  ledKwh: elecSplit.summary.ledKwhM2, equipKwh: elecSplit.summary.equipKwhM2,
}));
""")
    assert out["clearedYield"] == pytest.approx(6.5, abs=1e-6)
    assert out["clearedLai"] == 0.0
    assert out["clearedTr"] == 0.0
    assert out["ctHiLai"] > out["ctLowLai"] * 1.4
    assert out["ctHiY"] > out["ctLowY"] * 1.15
    assert out["cucHiY"] > out["cucLowY"] * 1.15
    assert out["ledKwh"] == 0.0
    assert out["equipKwh"] > 0.4

def test_simulation_horizon_does_not_change_first_twelve_hours():
    out = _run_node("""
import { runFullSimulation, STRATEGIES, SIM_STEP_S } from './docs/site/js/climate_crop_engine.js';
const run = days => runFullSimulation('wageningen', '2025-03-15', days, STRATEGIES.balanced, {},
  { padFanSpec: 'high', sideVentSpec: 'large' }, 12, 'rainy');
const a = run(1), b = run(60), c = run(120);
console.log(JSON.stringify({
  exact: JSON.stringify(a.finalState) === JSON.stringify(b.finalState) &&
    JSON.stringify(b.finalState) === JSON.stringify(c.finalState),
  n: a.finalState.totalSteps,
  dt: SIM_STEP_S,
  before: c.lastInput.state.elapsedHours,
  after: c.finalState.elapsedHours,
}));
""")
    assert out["exact"]
    assert out["n"] * out["dt"] == 43200
    assert out["after"] == 12
    assert out["after"] - out["before"] == pytest.approx(out["dt"] / 3600)


def test_evaporative_pad_cannot_dry_air_and_skips_saturated_conditions():
    out = _run_node("""
import { evaporativePadSupply, createInitialState, stepGreenhouse, wFromRh } from './docs/site/js/climate_crop_engine.js';
const h = (t,w) => 1.006*t + w*(2501 + 1.86*t);
const samples = [];
for (const t of [20,30,40]) for (const rh of [15,50,90,98,99,100]) for (const eta of [.72,.85]) {
  const pad = evaporativePadSupply(t,rh,eta), before = wFromRh(t,rh);
  samples.push([pad.w-before, t-pad.t, wFromRh(pad.t,100)-pad.w, h(t,before)-h(pad.t,pad.w)]);
}
const st = {...createInitialState(new Date('2025-06-15T12:00:00Z'), 'beijing'), t:32, rh:90, w:wFromRh(32,90)};
const act = {heat:0, ventLee:0, ventWind:0, es:0, bs:0, led:0, co2DoseRate:0, fogRate:0};
const humid = {tOut:30, rhOut:100, rad:500, parOut:1025, wind:1.5};
const off = stepGreenhouse(st,humid,act,300,{},{});
const saturated = stepGreenhouse(st,humid,act,300,{},{padFanSpec:'high'});
const dry = stepGreenhouse(st,{...humid,rhOut:25},act,300,{},{padFanSpec:'high'});
console.log(JSON.stringify({samples, saturated:saturated.fluxes.padFanActive, dry:dry.fluxes.padFanActive,
  sameFlow:off.ach===saturated.ach, saturatedElec:saturated.equipKwhM2}));
""")
    assert all(min(d_w, d_t, sat_margin) >= -1e-8 and abs(residual) < 1e-8
               for d_w, d_t, sat_margin, residual in out["samples"])
    assert not out["saturated"] and out["dry"] and out["sameFlow"]
    assert out["saturatedElec"] == 0


def test_manual_once_harvest_replays_and_keeps_water_evaporation_separate():
    out = _run_node("""
import { runFullSimulation, STRATEGIES, SIM_STEP_S } from './docs/site/js/climate_crop_engine.js';
const opts = {cropKey:'lettuce', harvestMode:'once', harvestDay:40, manualHarvestSeconds:[24*3600]};
const run = hrs => runFullSimulation('wageningen','2025-05-11',45,STRATEGIES.balanced,opts,{},hrs,'sunny');
const first = run(24).finalState, next = run(24+SIM_STEP_S/3600).finalState, end = run(48).finalState;
console.log(JSON.stringify({
  early:first.cropCleared, clear:next.cropCleared, yield:first.harvestedYieldKgM2, endYield:end.yieldFreshKgM2,
  lai:end.lai, height:end.plantHeightM, tr:next.fluxes.trGm2h, evap:next.fluxes.hydroEvapGm2h,
  latent:next.fluxes.qLatCropWm2, layers:next.fluxes.canopyLayers.map(l=>l.trGm2h),
}));
""")
    assert out["early"] and out["clear"] and out["yield"] > 0
    assert out["endYield"] == out["yield"]
    assert out["lai"] == out["height"] == out["tr"] == 0
    assert all(value == 0 for value in out["layers"])
    assert out["evap"] > 0
    assert out["latent"] == pytest.approx(out["evap"] / 3600 * 2450, abs=0.11)
