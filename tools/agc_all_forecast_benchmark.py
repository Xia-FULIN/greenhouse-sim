"""Four-edition AGC observational forecast comparison. JSON is written to stdout.

No future weather or device channels; no models are deployed or tuned on target
teams. Reference-only expanding ridge is refitted each seven days, with a
two-week burn-in and availability checks. Competing baselines use the same
paired score support. This is a retrospective forecast protocol with assumed
availability, not evidence that the files were published at observation time.

Run: python -B -m tools.agc_all_forecast_benchmark
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from itertools import combinations
import csv
import json
import math
from pathlib import Path
from statistics import fmean
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.agc_rolling_baseline_candidate import (  # noqa: E402
    DAY, HORIZONS, START, repeat_tick, solve,
)


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path("agc_editions_1_2_3")
CLOCK_SNAP_MAX = 1.0
BURN_DAYS = 14
REFIT_DAYS = 7
MIN_TRAIN = 120
ALPHA = 20.0
MODELS = ("persistence", "prior_day", "equal_blend", "reference_ridge")
RANGES = {"Tair_C": (-25, 65), "Rhair_pct": (0, 100), "CO2_ppm": (100, 5000),
          "PAR_umol_m2_s": (0, 5000)}
AGC4 = ("agrifusion", "ideas", "mugrow", "reference", "tomatonuts", "trigger")
COLS_COMMON = {"Tair_C": "Tair", "CO2_ppm": "CO2air"}


@dataclass
class Edition:
    key: str
    files: dict[str, Path]
    clock: str
    time_col: str
    columns: dict[str, str]
    excluded: set[str]


def discover(root: Path):
    def files(path, name):
        return {f.parent.name.lower(): f for f in sorted((root / path).glob("*/" + name))}
    agc1 = ARCHIVE / "agc1_2018/extracted"
    agc2 = ARCHIVE / "agc2_2019/extracted"
    agc3 = ARCHIVE / "agc3_2022"
    agc4 = Path("autonomous_greenhouse_challenge4_timeseries/timeseries")
    yield Edition("agc1_cucumber", files(agc1, "Greenhouse_climate.csv"), "serial", "GHtime",
                  {**COLS_COMMON, "Rhair_pct": "RHair"}, set())
    yield Edition("agc2_cherry_tomato", files(agc2, "GreenhouseClimate.csv"), "serial", "%time",
                  {**COLS_COMMON, "Rhair_pct": "Rhair", "PAR_umol_m2_s": "Tot_PAR"}, set())
    for season, folder, rejected in (
        ("winter", "1st Experiment/1st Experiment/TimeSeries_1stExperiment", set()),
        ("summer", "2nd Experiment/2nd Experiment/TimeSeries", {"monday-lettuce"}),
    ):
        yield Edition(f"agc3_{season}_lettuce", files(agc3 / folder, "GreenhouseClimate.xlsx"), "wall", "Date",
                      {**COLS_COMMON, "Rhair_pct": "Rhair", "PAR_umol_m2_s": "PARin"}, rejected)
    yield Edition("agc4_dwarf_tomato", {k: root / agc4 / f"{k}.csv" for k in AGC4}, "utc", "time",
                  {"Tair_C": "compartment/air_temperature", "Rhair_pct": "compartment/relative_humidity",
                   "CO2_ppm": "compartment/co2_concentration", "PAR_umol_m2_s": "compartment/par"}, set())


def clock(value, kind):
    try:
        if kind == "serial":
            days = float(value)
            if not math.isfinite(days):
                return None
            seconds = (days - 25569.0) * 86400
        else:
            if isinstance(value, datetime):
                date = value
            else:
                try:
                    date = datetime.fromisoformat(str(value).strip())
                except ValueError:
                    date = datetime.strptime(str(value).strip(), "%d-%m-%Y %H:%M")
            if kind == "utc":
                if date.utcoffset() is None:
                    return None
                date = date.astimezone(timezone.utc).replace(tzinfo=None)
            elif date.utcoffset() is not None:
                return None
            seconds = (date - START).total_seconds()
        tick = round(seconds / 300)
    except (TypeError, ValueError, OverflowError):
        return None
    delta = abs(seconds - tick * 300)
    return (tick, delta) if delta <= CLOCK_SNAP_MAX else None


def stamp(tick, kind):
    return (START + timedelta(minutes=5 * tick)).isoformat(timespec="minutes") + ("Z" if kind == "utc" else "")


def raw_rows(path):
    if path.suffix == ".xlsx":
        from openpyxl import load_workbook
        book = load_workbook(path, read_only=True, data_only=True)
        try:
            rows = book.active.iter_rows(values_only=True)
            columns = [str(x).strip() for x in next(rows)]
            if not all(columns.count(x) == 1 for x in columns if x not in ("", "None")):
                raise ValueError(f"Ambiguous XLSX header {path}")
            yield columns
            for row in rows:
                yield dict(zip(columns, row))
        finally:
            book.close()
    else:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.DictReader(stream, skipinitialspace=True)
            rows.fieldnames = [c.strip() for c in rows.fieldnames or ()]
            if len(set(rows.fieldnames)) != len(rows.fieldnames):
                raise ValueError(f"Ambiguous CSV header {path}")
            yield rows.fieldnames
            yield from rows


def read(path, ed):
    counters = Counter()
    maximum = 0.0
    seen = set()
    series = {key: {} for key in ed.columns}
    rows = raw_rows(path)
    with_fields = set(next(rows))
    required = {ed.time_col, *ed.columns.values()}
    if not required <= with_fields:
        raise ValueError(f"{path}: missing columns {sorted(required - with_fields)}")
    for row in rows:
        counters["raw"] += 1
        snapped = clock(row.get(ed.time_col), ed.clock)
        if snapped is None:
            counters["bad_or_offgrid_clock"] += 1
            continue
        tick, delta = snapped
        if delta:
            counters["snapped"] += 1
        maximum = max(maximum, delta)
        if tick in seen:
            counters["duplicate"] += 1
            # Never silently select one duplicate; each duplicate tick is discarded.
            for observed in series.values():
                observed.pop(tick, None)
            continue
        seen.add(tick)
        for target, observed in series.items():
            try:
                value = float(row.get(ed.columns[target]))
            except (ValueError, TypeError):
                counters[target + "_missing"] += 1
                continue
            low, high = RANGES[target]
            if low <= value <= high:
                observed[tick] = value
            else:
                counters[target + "_out_of_bounds"] += 1
    return series, {
        "sha256": sha256(path.read_bytes()).hexdigest(), "clock": ed.clock,
        "max_snap_s": round(maximum, 6),
        "counts": dict(counters),
        "channel_coverage": {k: {"n": len(v), "start": stamp(min(v), ed.clock), "end": stamp(max(v), ed.clock)}
                             if v else None for k, v in series.items()},
    }


def overlap(data):
    found = []
    comparison = []
    for left, right in combinations(sorted(data), 2):
        for target, av in data[left].items():
            bv = data[right][target]
            pairs = [(v, bv[t]) for t, v in av.items() if t in bv and
                     (target != "PAR_umol_m2_s" or min(v, bv[t]) > 20.0)]
            n = len(pairs)
            match = sum(abs(a-b) <= 0.0001 for a, b in pairs)
            varying = (n >= 96 and len({round(a, 4) for a, _ in pairs}) >= 10 and
                       len({round(b, 4) for _, b in pairs}) >= 10)
            flag = varying and match >= 0.80 * n
            info = {"left": left, "right": right, "target": target, "n": n, "match": match,
                    "fraction": match / n if n else None, "flag": flag}
            comparison.append(info)
            if flag:
                found.append(info)
    return found, comparison


def issue_range(low, high, stride):
    return range(low + (-low % stride), high + 1, stride)


def features(observed, issue, ahead, delay):
    known = issue - delay
    target = issue + ahead
    prev = repeat_tick(target, known)
    assert prev < known < target
    try:
        y0 = observed[known]
        y_repeat = observed[prev]
        trend = tuple(y0 - observed[known - s] for s in (6, 12, 36, 72, DAY))
    except KeyError:
        return None
    phase = 2 * math.pi * ((target % DAY) / DAY)
    return y0, y_repeat, (
        y0, y_repeat - y0, *trend, math.sin(phase), math.cos(phase),
        math.sin(2 * phase), math.cos(2 * phase),
    )


class Moments:
    def __init__(self, size):
        self.n = 0
        self.x = [0.0] * size
        self.y = 0.0
        self.xy = [0.0] * size
        self.xx = [[0.0] * size for _ in range(size)]

    def add(self, x, y):
        self.n += 1
        self.y += y
        for i, a in enumerate(x):
            self.x[i] += a
            self.xy[i] += a * y
            for j, b in enumerate(x[:i+1]):
                self.xx[i][j] += a * b

    def fit(self):
        mu = [x / self.n for x in self.x]
        my = self.y / self.n
        sd = [max(1e-6, math.sqrt(max(0.0, self.xx[i][i] / self.n - u*u))) for i, u in enumerate(mu)]
        a = [[(self.xx[max(i,j)][min(i,j)] - self.n * u * v) / (sd[i]*sd[j]) +
              (ALPHA if i == j else 0) for j, v in enumerate(mu)] for i, u in enumerate(mu)]
        b = [[(self.xy[i] - self.n * u * my) / sd[i]] for i, u in enumerate(mu)]
        w = [r[0] / scale for r, scale in zip(solve(a, b), sd)]
        at = my - sum(u * coef for u, coef in zip(mu, w))
        return at, w


def train(ref, ahead, delay, stride, blocks):
    rows = []
    for issue in issue_range(min(ref), max(ref) - ahead, stride):
        sample = features(ref, issue, ahead, delay)
        actual = ref.get(issue + ahead)
        if sample is not None and actual is not None:
            rows.append((issue + ahead, sample[2], actual - sample[0]))
    if not rows:
        return {}
    moments = Moments(len(rows[0][1]))
    models = {}
    i = 0
    for block in sorted(blocks):
        cutoff = block - delay
        while i < len(rows) and rows[i][0] <= cutoff:
            _, x, y = rows[i]
            moments.add(x, y)
            i += 1
        if moments.n >= MIN_TRAIN:
            models[block] = (*moments.fit(), moments.n, rows[i-1][0])
    return models


def score(data, models, target_name, epoch, ahead, delay, stride):
    counts = Counter()
    errors = {k: [0.0, 0.0, 0.0] for k in MODELS}
    dates = set()
    for issue in issue_range(min(data), max(data) - ahead, stride):
        counts["scheduled"] += 1
        model = models.get(epoch + ((issue - epoch) // (REFIT_DAYS * DAY)) * (REFIT_DAYS * DAY))
        sample = features(data, issue, ahead, delay)
        actual = data.get(issue + ahead)
        if model is None:
            counts["outside_fit_coverage"] += 1
        if sample is None:
            counts["incomplete_lags"] += 1
        if actual is None:
            counts["missing_target"] += 1
        if model is None or sample is None or actual is None:
            continue
        y0, old, x = sample
        intercept, w, _, latest_label = model
        assert latest_label + delay <= issue
        lo, hi = RANGES[target_name]
        candidate = max(lo, min(hi, y0 + intercept + sum(u * v for u, v in zip(x, w))))
        predictions = (y0, old, 0.5 * (y0 + old), candidate)
        for k, p in zip(MODELS, predictions):
            e = p - actual
            errors[k][0] += e*e
            errors[k][1] += abs(e)
            errors[k][2] += e
        counts["common"] += 1
        dates.add(issue // DAY)
    n = counts["common"]
    metrics = {m: {"rmse": math.sqrt(sq/n), "mae": abs_e/n, "bias": signed/n}
               for m, (sq, abs_e, signed) in errors.items()} if n else None
    return {"coverage": dict(counts), "score_dates": len(dates), "metrics": metrics}


def run(root, wanted, delays, stride):
    editions = {}
    for ed in discover(root):
        if wanted and ed.key not in wanted:
            continue
        print(f"Reading {ed.key}", file=sys.stderr, flush=True)
        ref = next((name for name in ed.files if name.startswith("ref")), None)
        if len(ed.files) != 6 or ref is None:
            raise ValueError(f"Expected six compartments for {ed.key}: {list(ed.files)}")
        sources = {}
        data = {}
        for k, f in ed.files.items():
            data[k], sources[f.relative_to(root).as_posix()] = read(f, ed)
        flags, comparisons = overlap(data)
        rows = []
        for target in ed.columns:
            reference = data[ref][target]
            if not reference:
                rows.append({"target": target, "error": "reference channel missing"})
                continue
            ignored = set(ed.excluded)
            # Withhold both non-Reference channels for near-duplicate non-Reference pairs.
            for f in flags:
                if f["target"] == target:
                    ignored.update({f["left"], f["right"]} - {ref})
            cohort = {k: channels[target] for k, channels in data.items()
                      if k != ref and k not in ignored and channels[target]}
            epoch = (min(reference) // DAY) * DAY
            period = REFIT_DAYS * DAY
            top = max((max(v) for v in cohort.values()), default=epoch)
            blocks = range(epoch + BURN_DAYS * DAY, top + 1, period)
            for d in delays:
                for h in HORIZONS:
                    models = train(reference, h*12, d//5, stride, blocks)
                    teams = {k: score(v, models, target, epoch, h*12, d//5, stride) for k, v in cohort.items()}
                    complete = [s["metrics"] for s in teams.values() if s["metrics"]]
                    mean = {m: {metric: fmean(s[m][metric] for s in complete)
                                for metric in ("rmse", "mae", "bias")} for m in MODELS} if complete else None
                    rows.append({"target": target, "horizon_h": h, "assumed_delay_min": d, "team_count": len(complete),
                                 "exclusions": sorted(ignored), "equal_team_mean": mean, "by_team": teams,
                                 "reference_fits": {stamp(k, ed.clock): {"n": model[2],
                                                                        "last_label": stamp(model[3], ed.clock)}
                                                    for k, model in models.items()}})
        editions[ed.key] = {"reference": ref, "clock": ed.clock, "sources": sources,
                            "known_excluded": sorted(ed.excluded), "overlap_flags": flags,
                            "overlap_checks": comparisons, "results": rows}
    return {"scope": "retrospective indoor-observation-only forecasts; no production acceptance",
            "availability": "nominal issue stamp plus one-second clock-snap guard; configurable assumed 0/10-minute fixed lag",
            "no_weather": "no past or future outdoor weather, no future control or crop-management information",
            "day_repeat": "strict earlier same clock on 24-hour grid; UTC for offset-aware AGC4, workbook wall for Excel",
            "fit": {"burn_in_days": BURN_DAYS, "refit_days": REFIT_DAYS, "min_reference_labels": MIN_TRAIN,
                    "ridge_penalty": ALPHA, "lags_min": [30, 60, 180, 360, 1440]},
            "stride_min": stride*5, "editions": editions}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT, help="project root containing raw AGC archives")
    p.add_argument("--edition", action="append", choices=("agc1_cucumber", "agc2_cherry_tomato", "agc3_winter_lettuce",
                                                          "agc3_summer_lettuce", "agc4_dwarf_tomato"))
    p.add_argument("--delay-min", type=int, action="append")
    p.add_argument("--stride-min", type=int, default=60)
    a = p.parse_args()
    delays = sorted(set(a.delay_min or (0,10)))
    if a.stride_min <= 0 or a.stride_min % 5 or any(k < 0 or k % 5 for k in delays):
        p.error("Delay/stride must be nonnegative/positive multiples of five minutes.")
    try:
        print(json.dumps(run(a.root.resolve(), a.edition, delays, a.stride_min//5), indent=2, allow_nan=False))
    except (ValueError, OSError, KeyError) as err:
        p.exit(2, f"Forecast benchmark unavailable: {err}\n")


if __name__ == "__main__":
    main()
