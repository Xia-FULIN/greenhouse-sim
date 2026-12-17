"""Input-independent AGC3 PAR audit (no production replay or data changes).

From the repository root: python tools/agc_summer_optics_candidate.py
Requires openpyxl and the official AGC3 workbook archives extracted under
agc_editions_1_2_3/agc3_2022. WUR dataset DOI 10.4121/21960932.v1.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from itertools import combinations
import json
import math
from pathlib import Path
from statistics import fmean
from types import SimpleNamespace
import sys

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, MicroclimateParams, exchange_inputs,
)
from tools.benchmark_four_editions import _read_agc3_crop_info

TEAMS = (
    "cva", "digital-cucumbers", "koala", "monday-lettuce",
    "reference", "veggie-might",
)
SEASONS = {
    "summer": ("2nd Experiment", "TimeSeries", date(2022, 5, 3), "agc3_exp2"),
    "winter": ("1st Experiment", "TimeSeries_1stExperiment", date(2022, 2, 3), "agc3_exp1"),
}
HARDWARE = EDITION_HARDWARE_SPECS["agc3_lettuce"]
STEP = timedelta(minutes=5)
# Fixed fitted-object bounds are below perfect transmission or zero daylight.
OPEN_TAU_BOUNDS = (0.15, 0.85)
BYPASS_BOUNDS = (0.0, 0.25)
# Catalog measurements are 15% direct / 24% diffuse for LUXOUS 1547 D FR.
# No beam/diffuse sensor is logged here; use the fixed midpoint as a proxy.
LUXOUS_ATTENUATION = (0.15 + 0.24) / 2
OBSCURA_ATTENUATION = 0.99


@dataclass(frozen=True)
class Reading:
    ts: datetime
    rad: float
    par_out: float
    par: float
    energy: float
    blackout: float
    led: float
    delta_energy: float | None
    delta_blackout: float | None

    @property
    def daylight(self) -> bool:
        return self.rad >= 20 and self.par_out >= 40

    @property
    def moving(self) -> bool:
        return self.delta_energy is not None and self.delta_blackout is not None and max(
            abs(self.delta_energy), abs(self.delta_blackout)
        ) >= 0.05


def on_grid(value: datetime) -> datetime | None:
    """Match ±2 s spreadsheet drift without flooring into previous intervals."""
    midnight = value.replace(hour=0, minute=0, second=0, microsecond=0)
    aligned = midnight + round((value - midnight) / STEP) * STEP
    return aligned if abs(value - aligned) <= timedelta(seconds=2) else None


def xlsx(path: Path, columns: tuple[str, ...]) -> dict[datetime, tuple[object, ...]]:
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = workbook.active.values
        headers = [str(x).strip() for x in next(rows)]
        wanted = [headers.index(key) for key in columns]
        result = {}
        for row in rows:
            if not isinstance(row[0], datetime) or (ts := on_grid(row[0])) is None:
                continue
            vals = tuple(row[i] for i in wanted)
            if ts in result and result[ts] != vals:
                raise ValueError(f"conflicting rows in {path.name} at {ts}")
            result[ts] = vals
        return result
    finally:
        workbook.close()


def valid(value, low: float, high: float) -> float | None:
    try:
        number = float(value)
    except (ValueError, TypeError):
        return None
    return number if low <= number <= high else None


def read_season(data_root: Path, season: str):
    edition, folder, planted, artifact = SEASONS[season]
    run = data_root / edition / edition / folder
    weather_path = run / "Weather.xlsx"
    if not weather_path.exists():
        weather_path = run.parent / "Weather.xlsx"
    weather = xlsx(weather_path, ("Iglob", "PARout"))
    published = ROOT / "docs" / "site" / "vendor" / f"{artifact}_full_cycle.json"
    with published.open(encoding="utf-8") as handle:
        params = MicroclimateParams(**json.load(handle)["meta"]["micro"])
    result, coverage, primary_par = {}, {}, {}
    for team in TEAMS:
        directory = run / team
        _mean_fw, _density, harvest = _read_agc3_crop_info(directory / "GreenhouseCrop.xlsx")
        if harvest is None:
            raise ValueError(f"missing Final Harvest date: {season}/{team}")
        end = date.fromisoformat(harvest)
        actual = xlsx(directory / "GreenhouseClimate.xlsx", ("PARin", "EnScr", "BlckScr"))
        command = xlsx(directory / "GreenhouseControls.xlsx", ("assim_vip",))
        counts = Counter()
        matched = []
        primary_par[team] = {}
        for ts, (pi, es, bs) in sorted(actual.items()):
            if not planted <= ts.date() <= end:
                continue
            counts["climate_rows"] += 1
            rad, po = weather.get(ts, (None, None))
            rad, po = valid(rad, 0, 1500), valid(po, 0, 3500)
            if rad is None or po is None:
                counts["invalid_weather"] += 1
                continue
            day = rad >= 20 and po >= 40
            counts["daylight_weather_rows"] += day
            primary = valid(pi, 20, 3500)
            if po > 40 and primary is not None and primary > 20:
                primary_par[team][ts] = primary
            led = valid(command.get(ts, (None,))[0], -0.1, 100.1)
            if led is None:
                counts["missing_led_command"] += 1
                counts["missing_daylight_led_command"] += day
                continue
            vals = (valid(pi, 0, 3500), valid(es, -0.1, 100.1), valid(bs, -0.1, 100.1))
            if any(v is None for v in vals):
                counts["invalid_target_or_screen"] += 1
                continue
            pi, es, bs = vals
            energy, blackout = clamp(es / 100), clamp(bs / 100)
            _prev_pi, prev_es, prev_bs = actual.get(ts - STEP, (None, None, None))
            prev_es, prev_bs = valid(prev_es, -0.1, 100.1), valid(prev_bs, -0.1, 100.1)
            matched.append(Reading(
                ts, rad, po, pi, energy, blackout, clamp(led / 100),
                energy - clamp(prev_es / 100) if prev_es is not None else None,
                blackout - clamp(prev_bs / 100) if prev_bs is not None else None,
            ))
            counts["scored_rows"] += 1
            counts["scored_daylight_rows"] += day
        result[team] = matched
        coverage[team] = dict(counts, harvest=end.isoformat())
    return params, result, coverage, primary_par


def clamp(x: float, low: float = 0, high: float = 1) -> float:
    return max(low, min(high, x))


def legacy_optics(row: Reading, params: MicroclimateParams) -> float:
    # Pass only genuine independent optical fields (no contemporaneous indoor PAR).
    par, *_ = exchange_inputs(
        HARDWARE, params, SimpleNamespace(rad=row.rad, par_out=row.par_out, density=25, wind=1),
        0, row.energy, row.blackout, row.led, 0, 0,
    )
    return par


def command_par(row: Reading) -> float:
    # Both branches use exactly the same nameplate lamp term. Command is not
    # metered photons: solar-only results are also reported separately.
    return row.led * HARDWARE.lamp_max_par_umol
@dataclass(frozen=True)
class Optics:
    open_tau: float
    blackout_bypass: float

    def solar(self, row: Reading) -> float:
        # Bypass is an in-situ path fraction (e.g. edges/sides/geometry), not
        # fabric transmittance. At 0% closure the two paths are identical.
        roof = row.par_out * self.open_tau * (1 - LUXOUS_ATTENUATION * row.energy)
        blocked_fraction = (1 - self.blackout_bypass) * OBSCURA_ATTENUATION * row.blackout
        return roof * (1 - blocked_fraction)

    def par(self, row: Reading) -> float:
        return self.solar(row) + command_par(row)


def fit_reference(reference: list[Reading], *, allow_bypass: bool = True) -> Optics:
    """Bounded least squares on only command-off summer Reference daylight."""
    fit_rows = [row for row in reference if row.daylight and row.led == 0]
    if not fit_rows:
        raise ValueError("no independently logged lamp-off Reference daylight rows")
    if allow_bypass and sum(row.blackout >= 0.30 for row in fit_rows) < 100:
        raise ValueError("insufficient partial/closed blackout rows to estimate bypass")
    base = [row.par_out * (1 - LUXOUS_ATTENUATION * row.energy) for row in fit_rows]
    scaled = [q * OBSCURA_ATTENUATION * row.blackout for q, row in zip(base, fit_rows)]
    zero = [q - w for q, w in zip(base, scaled)]
    xx = sum(q * q for q in zero)
    xz = sum(q * w for q, w in zip(zero, scaled))
    zz = sum(w * w for w in scaled)
    xy = sum(q * r.par for q, r in zip(zero, fit_rows))
    zy = sum(w * r.par for w, r in zip(scaled, fit_rows))
    yy = sum(r.par * r.par for r in fit_rows)

    def loss(bypass):
        denom = xx + 2 * bypass * xz + bypass * bypass * zz
        numer = xy + bypass * zy
        tau = clamp(numer / max(1e-9, denom), *OPEN_TAU_BOUNDS)
        return yy - 2 * tau * numer + tau * tau * denom, bypass, tau

    # Deterministic 0.001 bypass resolution; near exact, one-dimensional.
    grid = (k / 1000 for k in range(round(1000 * BYPASS_BOUNDS[1]) + 1)) if allow_bypass else (0.0,)
    _, bypass, tau = min(map(loss, grid))
    return Optics(tau, bypass)


def metrics(errors: list[float]) -> dict:
    return {
        "n": len(errors),
        "rmse": round(math.sqrt(fmean(e * e for e in errors)), 3),
        "mae": round(fmean(abs(e) for e in errors), 3),
        "bias_prediction_minus_measured": round(fmean(errors), 3),
    } if errors else {"n": 0, "rmse": None, "mae": None, "bias_prediction_minus_measured": None}


def score(rows: list[Reading], legacy: MicroclimateParams, models: dict[str, Optics]):
    groups = {
        "all": lambda r: True,
        "daylight": lambda r: r.daylight,
        "daylight_command_off": lambda r: r.daylight and r.led == 0,
        "daylight_command_on": lambda r: r.daylight and r.led > 0,
        "daylight_both_open": lambda r: r.daylight and max(r.energy, r.blackout) < 0.05,
        "daylight_energy_only": lambda r: r.daylight and r.energy >= 0.05 and r.blackout < 0.05,
        "daylight_blackout_partial": lambda r: r.daylight and 0.05 <= r.blackout < 0.95,
        "daylight_blackout_nearly_closed": lambda r: r.daylight and r.blackout >= 0.95,
        "daylight_screen_motion": lambda r: r.daylight and r.moving,
        "daylight_known_stationary": lambda r: r.daylight and r.delta_energy is not None
        and r.delta_blackout is not None and not r.moving,
        "daylight_prethreshold_80_100": lambda r: r.daylight and 80 <= r.rad <= 100,
        "daylight_postthreshold_100_120": lambda r: r.daylight and 100 < r.rad <= 120,
    }
    errors = [(r, {"baseline": legacy_optics(r, legacy) - r.par,
                   **{name: model.par(r) - r.par for name, model in models.items()}}) for r in rows]
    return {
        group: {name: metrics([e[name] for r, e in errors if keep(r)]) for name in ("baseline", *models)}
        for group, keep in groups.items()
    }


def par_pair_audit(primary: dict[str, dict[datetime, float]]) -> dict:
    """Audit exact channel matches before LED-command availability filtering."""
    pairs = {}
    flagged = []
    for left, right in combinations(TEAMS, 2):
        common = primary[left].keys() & primary[right].keys()
        matches = sum(abs(primary[left][ts] - primary[right][ts]) < 0.0001 for ts in common)
        fraction = matches / len(common) if common else None
        name = f"{left} / {right}"
        suspicious = len(common) >= 100 and fraction >= 0.80
        if suspicious:
            flagged.append((left, right))
        pairs[name] = {
            "n": len(common), "near_exact": matches,
            "near_exact_fraction": round(fraction, 6) if fraction is not None else None,
            "flagged": suspicious,
        }
    exclusion = {right if left == "reference" else left
                 for left, right in flagged if "reference" in (left, right)}
    return {
        "rule": "Timestamp match; raw primary PARin >20 in both, PARout>40, abs difference <0.0001; flags are duplicate-channel suspicions, not provenance findings.",
        "pairs": pairs,
        "flagged_pairs": flagged,
        "excluded_from_reference_holdout": sorted(exclusion),
    }


def by_team(rows, legacy, models, exclude=()):
    out = {team: score(traces, legacy, models) for team, traces in rows.items()}
    all_non_reference = [team for team in TEAMS if team != "reference"]
    strict_holdout = [team for team in all_non_reference if team not in exclude]
    out["holdout_teams"] = strict_holdout
    for label, cohort in (
        ("holdout_pooled", strict_holdout),
        ("all_non_reference_pooled", all_non_reference),
    ):
        out[label] = score([r for team in cohort for r in rows[team]], legacy, models)
    out["holdout_macro_rmse"] = {}
    for group in out["holdout_pooled"]:
        out["holdout_macro_rmse"][group] = {}
        for model in ("baseline", *models):
            values = [out[team][group][model]["rmse"] for team in strict_holdout
                      if out[team][group][model]["n"]]
            out["holdout_macro_rmse"][group][model] = round(fmean(values), 3) if values else None
    return out


def open_solar_anomalies(rows):
    """Describe anomalies without deleting them from fit or reported scores."""
    matched = [r for r in rows if r.daylight and r.led == 0 and max(r.energy, r.blackout) < 0.05]
    excess = [r for r in matched if r.par > r.par_out]
    highest = max(matched, key=lambda r: r.par / r.par_out, default=None)
    return {
        "n": len(matched), "indoor_gt_outdoor": len(excess),
        "indoor_gt_outdoor_150pct": sum(r.par > 1.5 * r.par_out for r in excess),
        "highest_ratio_example": ({
            "timestamp": highest.ts.isoformat(), "ratio": round(highest.par / highest.par_out, 3),
            "par_in": highest.par, "par_out": highest.par_out, "global_rad": highest.rad,
        } if highest else None),
    }


def self_test():
    ts = datetime(2022, 5, 3, 0, 5)
    assert on_grid(ts - timedelta(milliseconds=19)) == ts
    assert on_grid(ts - timedelta(seconds=3)) is None
    assert on_grid(datetime(2022, 5, 3, 23, 59, 59, 981000)) == datetime(2022, 5, 4)
    true = Optics(0.52, 0.11)
    readings = []
    for i in range(301):
        r = Reading(ts, 500, 1000, 0, (i % 11) / 10, (i % 5) / 4, 0, 0, 0)
        readings.append(Reading(r.ts, r.rad, r.par_out, true.par(r), r.energy, r.blackout, r.led, 0, 0))
    measured = fit_reference(readings)
    assert abs(measured.open_tau - true.open_tau) < 1e-10
    assert measured.blackout_bypass == true.blackout_bypass
    r = readings[0]
    assert math.isclose(legacy_optics(r, MicroclimateParams()), 1000 * 0.38 * 0.466 / 0.405)
    assert 0 <= measured.solar(r) <= r.par_out


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--data-root", type=Path, default=ROOT / "agc_editions_1_2_3" / "agc3_2022")
    cli.add_argument("--summer-only", action="store_true")
    cli.add_argument("--self-test", action="store_true", help="Check time join, bounds and parameter recovery without raw files")
    args = cli.parse_args()
    if args.self_test:
        self_test()
        print("AGC3 optics self-test passed")
        return
    summer_params, summer, summer_coverage, summer_primary = read_season(args.data_root, "summer")
    summer_audit = par_pair_audit(summer_primary)
    reference = summer["reference"]
    ref_days = sorted({r.ts.date() for r in reference if r.daylight and r.led == 0})
    split = ref_days[2 * len(ref_days) // 3]
    train = [r for r in reference if r.ts.date() < split]
    reserve = [r for r in reference if r.ts.date() >= split]
    early = {"catalog_no_bypass": fit_reference(train, allow_bypass=False), "candidate": fit_reference(train)}
    final = {"catalog_no_bypass": fit_reference(reference, allow_bypass=False), "candidate": fit_reference(reference)}
    report = {
        "units": "PAR metrics: µmol m^-2 s^-1; screen position/transfer fractions: 0–1",
        "boundary": "Conditional instrument-level PAR; measured exterior & screen positions, logged lamp command, no indoor target in input. Fit on lamp-off summer Reference only. No team targets used for tuning, but overlapping target channels are screened out of primary holdout aggregates. Disjoint late Reference dates diagnostic uses early fit; coefficients then refit on all summer Reference for cross-compartment scoring.",
        "input_notes": "Primary PARin/PARout only; malformed, non-finite, unmatched or missing values dropped on both arms. Logging commands are requests, not metered power. Weather source known; intra-day timing and sensor placement not proven. Time alignment is rounding only, no optimized lag. Winter Reference lamp commands out of period and are not recovered from PAR.",
        "summer_final_parameters": {key: vars(val) for key, val in final.items()},
        "summer_baseline_open_tau": HARDWARE.par_sol_trans * summer_params.tau_sol / 0.405,
        "summer_reference_temporal_holdback": {
            "first_test_date": split.isoformat(),
            "early_parameters": {key: vars(val) for key, val in early.items()},
            "score": score(reserve, summer_params, early),
        },
        "summer_coverage": summer_coverage,
        "summer_par_pair_audit": summer_audit,
        "summer_scores": by_team(summer, summer_params, final, summer_audit["excluded_from_reference_holdout"]),
        "summer_open_solar_anomalies": {team: open_solar_anomalies(rows) for team, rows in summer.items()},
    }
    if not args.summer_only:
        winter_params, winter, winter_coverage, winter_primary = read_season(args.data_root, "winter")
        winter_audit = par_pair_audit(winter_primary)
        report["winter_par_pair_audit"] = winter_audit
        report["winter_coverage"] = winter_coverage
        report["winter_frozen_summer_scores"] = by_team(
            winter, winter_params, final, winter_audit["excluded_from_reference_holdout"],
        )
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
