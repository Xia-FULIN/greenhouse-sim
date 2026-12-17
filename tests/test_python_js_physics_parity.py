"""CI parity gate ensuring Python and JS greenhouse physics stay synchronized.

Whenever core physical constants or thermal/moisture/CO2 equations are modified
in either ``greenhouse_digital_twin/physics/universal_microclimate.py`` or
``docs/site/js/climate_crop_engine.js``, this test suite catches drift across
both constants and multi-regime 1-hour dynamic simulations.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS,
    MicroclimateParams,
    StandardizedRow,
    UniversalMicroclimateSimulator,
)

ROOT = Path(__file__).resolve().parents[1]


def _run_node(script: str, payload: dict) -> dict:
    if not shutil.which("node"):
        pytest.skip("node runtime unavailable")
    out = subprocess.check_output(
        ["node", "--input-type=module", "-e", script, json.dumps(payload)],
        cwd=ROOT,
        text=True,
    )
    return json.loads(out)


def test_shared_physics_constants_match_python():
    """Python MicroclimateParams and JS SHARED_PHYSICS_PARAMS must never silently diverge."""
    js_params = _run_node(
        """
import { SHARED_PHYSICS_PARAMS } from './docs/site/js/climate_crop_engine.js';
console.log(JSON.stringify(SHARED_PHYSICS_PARAMS));
""",
        {},
    )
    py_p = MicroclimateParams()
    expected = {
        "capTh": py_p.cap_th,
        "capMass": py_p.cap_mass,
        "hMass": py_p.h_mass,
        "hMean": py_p.h_mean,
        "uCov": py_p.u_cov,
        "uCovScale": py_p.u_cov_scale,
        "uAdj": py_p.u_adj,
        "kVent": py_p.k_vent,
        "tauSol": py_p.tau_sol,
        "kCo2V": py_p.k_co2_v,
        "luxousSaving": 0.47,
        "obscuraSaving": 0.50,
    }
    for key, py_val in expected.items():
        assert key in js_params, f"Missing JS constant: {key}"
        assert js_params[key] == pytest.approx(py_val, rel=1e-9, abs=1e-9), (
            f"Physics constant drift on {key}: Python={py_val} vs JS={js_params[key]}"
        )


@pytest.mark.parametrize(
    "regime_name,weather,act,t_tol,rh_tol,co2_tol",
    [
        (
            "cold_night_closed",
            {"tOut": 5.0, "rhOut": 85.0, "rad": 0.0, "parOut": 0.0, "wind": 3.0},
            {"vl": 0.0, "vw": 0.0, "es": 0.0, "bs": 0.0, "led": 0.0},
            0.20,
            4.5,
            5.0,
        ),
        (
            "dual_screens_closed_night",
            {"tOut": 2.0, "rhOut": 90.0, "rad": 0.0, "parOut": 0.0, "wind": 4.0},
            {"vl": 0.0, "vw": 0.0, "es": 100.0, "bs": 100.0, "led": 0.0},
            0.20,
            4.5,
            5.0,
        ),
        (
            "sunny_venting_day",
            {"tOut": 22.0, "rhOut": 55.0, "rad": 550.0, "parOut": 1120.0, "wind": 3.5},
            {"vl": 65.0, "vw": 20.0, "es": 0.0, "bs": 0.0, "led": 0.0},
            1.0,
            6.5,
            10.0,
        ),
        (
            "high_rh_condensation_night",
            {"tOut": 4.0, "rhOut": 92.0, "rad": 0.0, "parOut": 0.0, "wind": 2.5},
            {"vl": 0.0, "vw": 0.0, "es": 0.0, "bs": 0.0, "led": 0.0},
            0.20,
            4.5,
            5.0,
        ),
    ],
)
def test_python_js_multi_regime_physics_parity(regime_name, weather, act, t_tol, rh_tol, co2_tol):
    """Verify 1-hour (12x5min) Python vs JS physics agreement across distinct operating regimes."""
    t0 = 20.0
    rh0 = 88.0 if regime_name == "high_rh_condensation_night" else 75.0
    co2_0 = 520.0
    density = 48.0

    rows = [
        StandardizedRow(
            ts=f"2024-09-10 00:{5 * i:02d}",
            t_out=weather["tOut"],
            rh_out=weather["rhOut"],
            rad=weather["rad"],
            par_out=weather["parOut"],
            wind=weather["wind"],
            rain=0.0,
            heat_em=-25.0,
            t_air=t0,
            rh_air=rh0,
            co2_air=co2_0,
            par_in=0.0,
            vent_lee=act["vl"] / 100.0,
            vent_wind=act["vw"] / 100.0,
            pipe_low=t0,
            pipe_grow=0.0,
            en_scr=act["es"] / 100.0,
            blk_scr=act["bs"] / 100.0,
            led=act["led"] / 100.0,
            co2_dose=0.0,
            density=density,
            hd_sp=0.0,
            heat_sp=18.0,
            vent_lee_sp=22.0,
            vent_wind_sp=24.0,
            min_lee_vent=0.0,
            min_pipe_temp=0.0,
            en_scr_sp=act["es"],
            blk_scr_sp=act["bs"],
            led_sp=act["led"],
        )
        for i in range(12)
    ]

    py_trace: list = []
    sim = UniversalMicroclimateSimulator(
        EDITION_HARDWARE_SPECS["agc4_dwarf_tomato"],
        create_crop_model("dwarf_tomato"),
    )
    sim.run(rows, closed_loop=False, trace=py_trace)
    py_t, py_rh, py_co2 = py_trace[-1][:3]

    js_last = _run_node(
        """
import { createInitialState, stepGreenhouse, wFromRh } from './docs/site/js/climate_crop_engine.js';
const { weather, act, t0, rh0, co2_0, density } = JSON.parse(process.argv[1]);
let s = createInitialState(new Date('2024-09-10T00:00:00Z'), 'wageningen', density, 'dwarf_tomato');
Object.assign(s, { t: t0, tMass: t0, w: wFromRh(t0, rh0), rh: rh0, co2: co2_0, pipeTempC: t0 });
for (let i = 0; i < 12; i++) {
  s = stepGreenhouse(
    s,
    { rad: weather.rad, parOut: weather.parOut, tOut: weather.tOut, rhOut: weather.rhOut, wind: weather.wind },
    { es: act.es, bs: act.bs, led: act.led, ventLee: act.vl, ventWind: act.vw, heat: 0, co2DoseRate: 0, fogRate: 0 },
    300,
    { cropKey: 'dwarf_tomato', densityPlantsM2: density },
    { standalone: false, leakageM3M2H: 1.8 }
  );
}
console.log(JSON.stringify({ t: s.t, rh: s.rh, co2: s.co2 }));
""",
        {"weather": weather, "act": act, "t0": t0, "rh0": rh0, "co2_0": co2_0, "density": density},
    )

    assert abs(js_last["t"] - py_t) <= t_tol, (
        f"[{regime_name}] T drift: py={py_t:.3f}C vs js={js_last['t']:.3f}C (tol={t_tol})"
    )
    assert abs(js_last["rh"] - py_rh) <= rh_tol, (
        f"[{regime_name}] RH drift: py={py_rh:.2f}% vs js={js_last['rh']:.2f}% (tol={rh_tol})"
    )
    assert abs(js_last["co2"] - py_co2) <= co2_tol, (
        f"[{regime_name}] CO2 drift: py={py_co2:.1f} vs js={js_last['co2']:.1f} (tol={co2_tol})"
    )
