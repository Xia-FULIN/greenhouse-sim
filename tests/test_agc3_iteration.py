"""AGC3 data contracts: score on independent inputs; align only export jitter."""
import datetime

from tools import benchmark_four_editions as bench
from tools.agc3_climate_candidate import decision


def test_five_minute_alignment_carries_subsecond_jitter_not_real_offsets():
    assert bench.agc3_grid_time("2022-05-02 00:04:59.981") == "2022-05-02 00:05"
    assert bench.agc3_grid_time(datetime.datetime(2022, 5, 2, 23, 59, 59, 981000)) == "2022-05-03 00:00"
    assert bench.agc3_grid_time("02-05-2022 00:05:02") == "2022-05-02 00:05"
    assert bench.agc3_grid_time("2022-05-02 00:05:02.001") is None
    assert bench.agc3_grid_time("2022-05-02T00:05:00+02:00") is None
    assert bench.agc3_grid_time("bad") is None


def test_five_minute_alignment_discards_conflicting_slots_and_dedupes_exact_rows():
    raw = [
        {"Date": "2022-05-02 00:04:59.981", "PARin": 10},
        {"Date": "2022-05-02 00:05:00", "PARin": 10},
        {"Date": "2022-05-02 00:10:00", "PARin": 20},
        {"Date": "2022-05-02 00:10:01", "PARin": 21},
        {"Date": "2022-05-02 00:15:04", "PARin": 30},
    ]
    audit = {}
    assert bench.agc3_grid_rows(raw, align=True, audit=audit) == [("2022-05-02 00:05", {"PARin": 10})]
    assert audit == {"raw": 5, "shifted_minute": 1, "off_grid": 1, "duplicates": 2,
                     "conflicting_slots": 1, "retained": 1}


def test_agc3_command_only_lighting_does_not_read_par_target_or_future_controls(tmp_path, monkeypatch):
    team = tmp_path / "reference"
    team.mkdir()
    for name in ("GreenhouseControls.xlsx", "GreenhouseClimate.xlsx"):
        (team / name).touch()
    (tmp_path / "Weather.xlsx").touch()
    monkeypatch.setattr(bench, "_read_agc3_crop_info", lambda path: (200.0, {}, None))
    stamps = [f"2022-05-02 00:{m:02}" for m in (0, 5, 10, 15, 20)]
    weather = [{"Date": t, "Tout": 12, "Rhout": 70, "Iglob": 0, "PARout": 0} for t in stamps]
    ctrl = [{"Date": "2022-05-02 00:04:59.981", "assim_vip": 40},
            {"Date": stamps[0], "assim_vip": 0},
            {"Date": stamps[2], "assim_vip": 0},
            {"Date": stamps[3], "assim_vip": 150}]
    climate = [{"Date": t, "Tair": 20, "Rhair": 70, "PARin": p, "AssimLight": 100}
               for t, p in zip(stamps, (150, 0, 230, 250, 190))]
    source = {"Weather.xlsx": weather, "GreenhouseClimate.xlsx": climate, "GreenhouseControls.xlsx": ctrl}
    monkeypatch.setattr(bench, "_read_xlsx_dicts", lambda path: source[path.name])
    lights, clocks = {}, {}
    rows, _ = bench.load_agc3(tmp_path, led_input="logged_command", align_clock=True,
                             lighting_audit=lights, clock_audit=clocks)["reference"]
    assert [row.led for row in rows] == [0, 0.4, 0, 0, 0]
    assert [row.led_sp for row in rows] == [0, 40, 0, 0, 0]
    assert lights["reference"] == {"known_commands": 3, "positive_commands": 1, "unknown_commands": 2}
    assert clocks["reference"]["controls"]["shifted_minute"] == 1
    for row in climate:
        row["PARin"] = 1000 - row["PARin"]
    changed, _ = bench.load_agc3(tmp_path, led_input="logged_command", align_clock=True)["reference"]
    assert [row.led for row in changed] == [row.led for row in rows]
    assert [row.par_in for row in changed] != [row.par_in for row in rows]
    # Legacy path intentionally preserved and still distinguishes its target-derived lamp inference.
    legacy, _ = bench.load_agc3(tmp_path)["reference"]
    assert legacy[0].led == 1


def test_improvement_never_promoted_if_winter_transfer_fails():
    base = {"t": 3.0, "rh": 12.0, "ah": 2.0, "co2": 200}
    good = dict(base, t=2.8)
    bad = dict(base, rh=13.0)
    accepted = decision(base, good, base, base)
    rejected = decision(base, good, base, bad)
    assert accepted["status"] == "research_candidate" and not accepted["published_default_changed"]
    assert not rejected["gates"]["winter_transfer_not_worse"]
    assert rejected["status"] == "do_not_promote"

def test_scored_diagnostics_never_include_imputed_records():
    from dataclasses import replace

    from tools.build_four_editions_web_data import IISIParams, MicroclimateParams, _sim_core

    row = bench.StandardizedRow(
        ts="2022-05-02 00:00", t_air=20, rh_air=75, par_in=0, co2_air=500,
        pipe_low=0, pipe_grow=0, en_scr=0, blk_scr=0, vent_lee=0, vent_wind=0,
        led=0, hd_sp=0, co2_dose=0, density=25, t_out=15, rh_out=75, rad=0,
        par_out=0, wind=1, rain=0, heat_em=-20, heat_sp=16, vent_lee_sp=22,
        vent_wind_sp=24, min_lee_vent=0, min_pipe_temp=0, en_scr_sp=0, blk_scr_sp=0, led_sp=0,
    )
    missing = replace(row, ts="2022-05-02 00:05", imputed=True, par_in=None, co2_air=None)
    next_row = replace(row, ts="2022-05-02 00:10")
    args = ([row, missing, next_row], "agc3_lettuce", "lettuce",
            MicroclimateParams(), IISIParams(), None, None, False, False)
    scored = []
    with_trace = _sim_core(*args, collect_hourly=False, on_scored_step=lambda r, *metrics: scored.append(r.ts))
    assert scored == [row.ts, next_row.ts]
    assert with_trace == _sim_core(*args, collect_hourly=False)

def test_duplicate_channel_screen_requires_sustained_variable_overlap():
    from tools.agc3_channel_overlap import channel_overlap

    varied = {i: 100.0 + i for i in range(125)}
    shared_with_noise = {i: value + 0.000001 for i, value in varied.items()}
    flat = dict.fromkeys(varied, 300)
    shifted = {i: value + 5 for i, value in varied.items()}
    result = channel_overlap(varied, shared_with_noise, 20, 2500)
    assert result == {"samples": 125, "agreed": 125, "pct": 100.0, "screen_flag": True}
    assert not channel_overlap(flat, flat, 20, 2500)["screen_flag"]
    assert not channel_overlap(varied, shifted, 20, 2500)["screen_flag"]
