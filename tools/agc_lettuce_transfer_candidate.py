"""AGC 3 observed-input lettuce transfer audit; not a forecast or production model.

Usage (from repo root): python -B tools/agc_lettuce_transfer_candidate.py
Optional: --data-root PATH --details --include-harvest-day (timing sensitivity).
Reads the 12 official climate/harvest workbooks; writes no result or cache files.
For each fold use ONLY the opposite season's Reference labels to fit. Other
teams in BOTH seasons, and all target-season labels, are excluded from fitting.
The target crop's recorded density and harvest date are replay inputs, so its
predictions are conditional estimates at observed end dates, not forecasts.

The two-pool simulator is the existing simplified Van Henten-inspired crop
model (doi:10.1016/S0308-521X(94)90280-1). Reference-only fit bounds and the
DM bounds are declared engineering priors, not estimates from target labels.
Fresh mass is not dry mass: a paired dry:wet ratio is always computed from
the same sampled plants. Reference fraction × full Reference mean FW gives
a dry mass proxy for the whole group, not a measured whole-group dry weight.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
import json
import math
from pathlib import Path
from statistics import mean
import sys

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from greenhouse_digital_twin.crop.crop_models import LettuceCropModel


STEP_S = 300.0
K_BOUNDS = (0.04, 0.35)
DM_BOUNDS = (0.034, 0.052)  # Existing crop model bounds; explicit extrapolation limit.
SEASONS = {"winter": "1st Experiment", "summer": "2nd Experiment"}
PLANTING_DATES = {"winter": date(2022, 2, 3), "summer": date(2022, 5, 3)}  # AGC 3 paper, Table 1.
START_DENSITY_PRIOR = 92.0  # Nominal initial heads/m² in WUR Sensors 23(6):2929, §2.2.
NAMES = (
    "reference_fresh_constant", "stock_unfitted", "stock_fit_ref_fresh",
    "ref_dry_constant_dm", "ref_dry_bounded_dm", "ref_dry_bounded_dm_vpd",
)


@dataclass(frozen=True)
class End:
    harvest: date
    fresh: float
    fresh_n: int
    dm: float | None
    paired_n: int
    density: dict[date, float]


@dataclass
class Plot:
    season: str
    team: str
    end: End
    trace: list[tuple[float, float, float, float, float, float]]
    first: str
    last: str
    expected: int
    density_prior_rows: int
    raw_missing: int
    secondary_par_rows: int


def clamp(x, lo, hi):
    return min(hi, max(lo, x))


def number(value):
    if value is None or isinstance(value, bool):
        return None
    try:
        x = float(value)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def stamp(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, date):
        return datetime.combine(value, time.min)
    if isinstance(value, str):
        for fmt in ("%d-%m-%Y %H:%M", "%d-%m-%Y", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
            try:
                return datetime.strptime(value.strip(), fmt)
            except ValueError:
                pass
    return None


def load_end(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        rows = iter(wb["Final Harvest"].values)
        header = next(rows)
        harvest = stamp(header[1])
        if harvest is None:
            raise ValueError(f"Missing harvest date: {path}")
        fresh, pairs = [], []
        for row in rows:
            if len(row) < 7:
                continue
            idx, wet, dry = number(row[0]), number(row[3]), number(row[6])
            if idx is None or wet is None or wet <= 10:  # Match benchmark sample rule.
                continue
            fresh.append(wet)
            if dry is not None and 0 < dry < wet:
                pairs.append((wet, dry))
        density = {}
        for row in wb["Plant Density"].values:
            ts, value = stamp(row[0]), number(row[1])
            if ts and value is not None and value > 0:
                density[ts.date()] = value
    finally:
        wb.close()
    if not fresh or not density:
        raise ValueError(f"Missing fresh or density records: {path}")
    return End(harvest.date(), mean(fresh), len(fresh),
               sum(d for _, d in pairs) / sum(w for w, _ in pairs) if pairs else None,
               len(pairs), density)


def load_plot(heat_path, season, include_harvest_day):
    end = load_end(heat_path.with_name("GreenhouseCrop.xlsx"))
    # Harvest hour is not documented in the workbook. Default exclude that
    # whole calendar day to avoid using measurements after actual removal.
    start = datetime.combine(PLANTING_DATES[season], time.min)
    limit = datetime.combine(end.harvest + timedelta(days=int(include_harvest_day)), time.min)
    steps = []
    seen = set()
    density_at = iter(sorted(end.density.items()))
    change = next(density_at, None)
    dens, assumed = START_DENSITY_PRIOR, True
    n_prior = bad = n_par_proxy = 0
    t0 = t1 = None
    wb = openpyxl.load_workbook(heat_path, read_only=True, data_only=True)
    try:
        rows = iter(wb.active.values)
        header = {name: i for i, name in enumerate(next(rows))}
        source = ("Date", "Tair", "Rhair", "PARin", "PARin_sigrow", "CO2air")
        assert all(k in header for k in source), heat_path
        for row in rows:
            when, ta, rh, par, alt_par, co2 = (row[header[c]] if header[c] < len(row) else None for c in source)
            ts = stamp(when)
            if ts is None or not start <= ts < limit or ts in seen:
                continue
            if t1 is not None and ts < t1:
                raise ValueError(f"Nonmonotonic timestamps must be audited: {heat_path}")
            seen.add(ts)
            t0 = ts if t0 is None else t0
            t1 = ts
            while change is not None and change[0] <= ts.date():
                dens, assumed = change[1], False
                change = next(density_at, None)
            ta, rh, par, alt_par, co2 = (number(x) for x in (ta, rh, par, alt_par, co2))
            is_alt_par = par is None or not -5 <= par <= 2500
            if is_alt_par:
                par = alt_par
            # Complete, measured cases; don't replace missing timestamps or
            # missing CO₂, temperature or humidity with climatology/long fills.
            if (ta is None or not 8 <= ta <= 38 or rh is None or not 15 <= rh <= 100
                    or par is None or not -5 <= par <= 2500 or co2 is None or not 250 <= co2 <= 1800):
                bad += 1
                continue
            es = .61078 * math.exp(17.2694 * ta / (ta + 237.29))
            vpd = es * (1 - rh / 100)
            hd = vpd * 2166.79 / (ta + 273.15)  # kPa -> g/m³
            steps.append((ta, max(0.0, par), co2, hd, dens, vpd))
            n_prior += int(assumed)
            n_par_proxy += int(is_alt_par)
    finally:
        wb.close()
    if t0 is None or not steps:
        raise ValueError(f"No valid measured observations: {heat_path}")
    return Plot(season, heat_path.parent.name, end, steps, t0.isoformat(), t1.isoformat(),
                int((limit - start).total_seconds() // STEP_S), n_prior, bad, n_par_proxy)


def simulate(trace, gain, vpd_stress=False):
    model = LettuceCropModel(k_yield=gain)
    for ta, par, co2, hd, dens, vpd in trace:
        if vpd_stress:
            # Declared sensitivity, not fitted: at high VPD reduce gross
            # assimilation a bounded amount. This is not root water stress.
            # Direction is defensible; the hinge and amplitude are engineering
            # assumptions, not coefficients transferred from Planta (2025).
            model.k_yield = gain * (1 - .20 * clamp(vpd - 1.0, 0.0, 1.0))
        model.step(t_air_c=ta, hd_gm3=hd, co2_ppm=co2, par_canopy_umol=par,
                   density=dens, growing_area_ratio=.167, day_elapsed=0., dt_s=STEP_S)
    return model.x_s + model.x_ns, model.dm_fraction


def fit_one(ref, label, *, dry=False, vpd_stress=False):
    """One monotone gain fit to one source endpoint; report any bound hit."""
    lo, hi = K_BOUNDS
    def endpoint(k):
        dw, frac = simulate(ref.trace, k, vpd_stress)
        return dw if dry else dw / frac
    if label <= endpoint(lo):
        return lo, "lower"
    if label >= endpoint(hi):
        return hi, "upper"
    for _ in range(18):
        mid = .5 * (lo + hi)
        if endpoint(mid) < label:
            lo = mid
        else:
            hi = mid
    return .5 * (lo + hi), None


def train(ref):
    if ref.end.dm is None:
        raise ValueError(f"Source Reference has no paired-dry endpoint: {ref.season}")
    fw, dm = ref.end.fresh, ref.end.dm
    dw_proxy = fw * dm
    k_fresh, bound_fresh = fit_one(ref, fw)
    k_dry, bound_dry = fit_one(ref, dw_proxy, dry=True)
    k_vpd, bound_vpd = fit_one(ref, dw_proxy, dry=True, vpd_stress=True)
    frac_ref_model = simulate(ref.trace, k_dry)[1]
    return {
        "reference_fresh": fw, "reference_paired_dm": dm, "reference_dry_proxy": dw_proxy,
        "reference_paired_n": ref.end.paired_n, "stock_gain": k_fresh, "dry_gain": k_dry,
        "vpd_gain": k_vpd, "bound_hits": [bound_fresh, bound_dry, bound_vpd],
        "reference_model_dm": frac_ref_model,
    }


def predict(trace, fit):
    base_dw, base_dm = simulate(trace, LettuceCropModel().k_yield)
    stock_dw, stock_dm = simulate(trace, fit["stock_gain"])
    dry_dw, raw_dm = simulate(trace, fit["dry_gain"])
    vpd_dw, _ = simulate(trace, fit["vpd_gain"], vpd_stress=True)
    paired_ref = fit["reference_paired_dm"]
    # Retain only half the existing light/HD/T effect about the measured
    # source intercept. Predetermined shrinkage guards an uncertain transfer
    # of water content rather than claiming a new source-fitted slope.
    bounded_dm = clamp(paired_ref + .5 * (raw_dm - fit["reference_model_dm"]), *DM_BOUNDS)
    return dict(zip(NAMES, (
        (fit["reference_fresh"], None, None),
        (base_dw / base_dm, base_dw, base_dm),
        (stock_dw / stock_dm, stock_dw, stock_dm),
        (dry_dw / paired_ref, dry_dw, paired_ref),
        (dry_dw / bounded_dm, dry_dw, bounded_dm),
        (vpd_dw / bounded_dm, vpd_dw, bounded_dm),
    )))


def scores(predictions):
    return {
        "n": len(predictions),
        "mape_pct": round(mean(100 * abs(p / a - 1) for p, a in predictions), 2),
        "mae_g": round(mean(abs(p - a) for p, a in predictions), 2),
        "bias_g": round(mean(p - a for p, a in predictions), 2),
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--data-root", type=Path, default=ROOT / "agc_editions_1_2_3/agc3_2022")
    cli.add_argument("--include-harvest-day", action="store_true")
    cli.add_argument("--details", action="store_true")
    args = cli.parse_args()
    plots = {}
    for season, folder in SEASONS.items():
        paths = sorted((args.data_root / folder).rglob("GreenhouseClimate.xlsx"))
        if len(paths) != 6:
            raise SystemExit(f"Expected 6 WUR {season} workbooks; found {len(paths)} under {args.data_root / folder}")
        plots[season] = {p.parent.name: load_plot(p, season, args.include_harvest_day) for p in paths}
        if len(plots[season]) != 6 or "reference" not in plots[season]:
            raise SystemExit(f"Expected unique team names and Reference for {season}")
    pooled = {n: [] for n in NAMES}
    fold_reports, details = {}, []
    for target, source in (("winter", "summer"), ("summer", "winter")):
        fit = train(plots[source]["reference"])
        errors = {n: [] for n in NAMES}
        for name, plot in plots[target].items():
            result = predict(plot.trace, fit)
            actual = plot.end.fresh
            heldout = name != "reference"
            for method, (fresh, _, _) in result.items():
                if heldout:
                    errors[method].append((fresh, actual))
                    pooled[method].append((fresh, actual))
            details.append({
                "season": target, "team": name, "scored": heldout,
                "coverage_pct": round(100 * len(plot.trace) / plot.expected, 2),
                "accepted_steps": len(plot.trace), "expected_steps": plot.expected,
                "invalid_rows": plot.raw_missing, "density_prior_steps": plot.density_prior_rows,
                "alternate_par_steps": plot.secondary_par_rows,
                "first": plot.first, "last": plot.last, "harvest_date": str(plot.end.harvest),
                "fresh_n": plot.end.fresh_n, "dry_pairs": plot.end.paired_n,
                "observed_fresh_g": round(actual, 3), "observed_paired_dm": plot.end.dm,
                "predictions": {method: {"fresh_g": round(put[0], 3), "dry_g": put[1], "dm": put[2]}
                                for method, put in result.items()},
            })
        fold_reports[target] = {"trained_only_on": source + "_reference", "fit": fit,
                                "scores": {method: scores(vals) for method, vals in errors.items()}}
    payload = {
        "mode": "observed-input, known harvest date; no target labels enter prediction",
        "include_harvest_day": args.include_harvest_day,
        "pooled_non_reference": {method: scores(vals) for method, vals in pooled.items()},
        "target_seasons": fold_reports,
        "minimum_complete_observation_pct": min(row["coverage_pct"] for row in details),
        "minimum_paired_dry_count": min(row["dry_pairs"] for row in details),
    }
    if args.details:
        payload["teams"] = details
    print(json.dumps(payload, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
