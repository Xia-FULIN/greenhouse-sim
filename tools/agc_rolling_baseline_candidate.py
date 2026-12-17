"""Causal AGC #3 temperature/RH/PAR forecast benchmark, not a production model.

Train fixed-method ridge on the winter Reference compartment. Use five summer
non-Reference teams only for evaluation, with exactly matched target support for
every model. Reading the instrument's historical timestamp as its availability
is an assumption, not evidence; --delay-min stress tests a constant lag.

Run from a checkout with the official AGC3 XLSX files and openpyxl, e.g.
    python tools/agc_rolling_baseline_candidate.py --delay-min 10
JSON goes to stdout. This tool never rewrites data or packaged replays.
"""

from __future__ import annotations

import argparse
from collections import Counter
from collections.abc import Iterable, Mapping
from datetime import datetime, timedelta
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import fmean
from typing import NamedTuple

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1] / "agc_editions_1_2_3" / "agc3_2022"
WINTER = Path("1st Experiment/1st Experiment/TimeSeries_1stExperiment")
SUMMER = Path("2nd Experiment/2nd Experiment/TimeSeries")
START = datetime(1970, 1, 1)
DAY = 288
GRID_TOLERANCE_SECONDS = 1.0  # Excel timestamp representation, not interpolation
HORIZONS = (1, 6, 12, 24, 48)
SUMMER_TEAMS = ("cva", "digital-cucumbers", "koala", "monday-lettuce", "veggie-might")
TARGETS = ("Tair_C", "Rhair_pct", "PARin_umol_m2_s")
MODELS = ("persistence", "previous_day", "equal_blend", "winter_reference_ridge")
FRAMES = (("Tair", -25.0, 65.0), ("Rhair", 0.0, 100.0), ("PARin", 0.0, 5000.0))
WEATHER_FIELDS = (("Tout", -45.0, 65.0), ("Rhout", 0.0, 100.0), ("PARout", 0.0, 5000.0), ("Windsp", 0.0, 50.0))
ALPHA = 20.0  # fixed standardized-features penalty; not selected using summer scores

Vector = tuple[float, ...]
Series = Mapping[int, Vector]


class Example(NamedTuple):
    issue: int
    target: int
    current: Vector
    yesterday: Vector
    features: Vector


def to_tick(value: object) -> tuple[int, float] | None:
    if not isinstance(value, datetime):
        if not isinstance(value, str) or value.startswith("["):
            return None
        for form in ("%d-%m-%Y %H:%M", "%d-%m-%Y %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
            try:
                value = datetime.strptime(value.strip(), form)
                break
            except ValueError:
                continue
        else:
            return None
    seconds = (value - START).total_seconds()
    tick = round(seconds / 300)
    offset = abs(seconds - tick * 300)
    return (tick, offset) if offset <= GRID_TOLERANCE_SECONDS else None


def stamp(tick: int) -> str:
    return (START + timedelta(minutes=5 * tick)).isoformat(timespec="minutes")


def read_xlsx(path: Path, fields: tuple) -> tuple[dict[int, Vector], dict]:
    book = load_workbook(path, read_only=True, data_only=True)
    seen: set[int] = set()
    rows: dict[int, Vector] = {}
    flags: Counter = Counter()
    largest_snap = 0.0
    try:
        reader = book.active.iter_rows(values_only=True)
        header = {str(name).strip(): i for i, name in enumerate(next(reader))}
        indices = [header["Date"], *(header[f[0]] for f in fields)]
        for row in reader:
            flags["rows"] += 1
            snapped = to_tick(row[indices[0]])
            if snapped is None:
                flags["bad_or_offgrid_timestamp"] += 1
                continue
            tick, offset = snapped
            largest_snap = max(largest_snap, offset)
            if offset:
                flags["snapped_excel_timestamp"] += 1
            if tick in seen:
                flags["duplicate_timestamp_rows"] += 1
                rows.pop(tick, None)
                continue
            seen.add(tick)
            try:
                result = tuple(float(row[i]) for i in indices[1:])
            except (ValueError, IndexError, TypeError):
                flags["non_numeric_channel"] += 1
                continue
            if not all(low <= value <= high for value, (_, low, high) in zip(result, fields)):
                flags["out_of_bounds_channel"] += 1
                continue
            rows[tick] = result
    finally:
        book.close()
    if not rows:
        raise ValueError(f"No usable five-minute timestamps in {path}")
    flags["valid_complete_rows"] = len(rows)
    return rows, {
        "sha256": sha256(path.read_bytes()).hexdigest(),
        "first_timestamp": stamp(min(rows)),
        "last_timestamp": stamp(max(rows)),
        "max_excel_grid_snap_seconds": round(largest_snap, 6),
        "counts": dict(flags),
    }


def repeat_tick(target: int, available_through: int) -> int:
    """Last strictly earlier same-wall-clock day, even at 24/48h horizons."""
    return target - (((target - available_through) // DAY) + 1) * DAY


def issue_features(climate: Series, weather: Series, issue: int, lookahead: int, delay: int) -> Example | None:
    # Issue time includes the one-second Excel clock guard, so no requested
    # observation can fall after this assumed as-of time plus its declared lag.
    # No indexing of climate/weather at target (or any tick past known) here.
    known, target = issue - delay, issue + lookahead
    repeat = repeat_tick(target, known)
    assert repeat < known < target
    try:
        current, prev, prior, cycle = (climate[k] for k in (known, known - 6, known - 12, known - DAY))
        yesterday = climate[repeat]
        outdoor, outdoor_prev, outdoor_repeat = (weather[k] for k in (known, known - 6, repeat))
    except KeyError:
        return None
    day_phase = 2 * math.pi * ((target % DAY) / DAY)
    features = (
        *current,
        *(a - b for a, b in zip(current, prev)),
        *(a - b for a, b in zip(current, prior)),
        *(a - b for a, b in zip(current, cycle)),
        *(b - a for a, b in zip(current, yesterday)),
        *outdoor,
        *(a - b for a, b in zip(outdoor[:3], outdoor_prev[:3])),
        *outdoor_repeat[:3],
        math.sin(day_phase),
        math.cos(day_phase),
    )
    return Example(issue, target, current, yesterday, features)


def sample(climate: Series, weather: Series, lookahead: int, delay: int, stride: int):
    low, high = min(climate), max(climate)
    for issue in range(low + (-low % stride), high - lookahead + 1, stride):
        ex = issue_features(climate, weather, issue, lookahead, delay)
        target = issue + lookahead
        yield ex, climate.get(target)


def solve(matrix: list[list[float]], rhs: list[list[float]]) -> list[list[float]]:
    """Solve small positive-definite ridge normal system with pivoting."""
    rows = [a + b for a, b in zip(matrix, rhs)]
    size = len(rows)
    for j in range(size):
        pivot = max(range(j, size), key=lambda k: abs(rows[k][j]))
        rows[j], rows[pivot] = rows[pivot], rows[j]
        p = rows[j][j]
        if abs(p) < 1e-12:
            raise ValueError("Singular ridge system")
        rows[j] = [c / p for c in rows[j]]
        for i, r in enumerate(rows):
            if i != j and r[j] != 0:
                val = r[j]
                rows[i] = [a - val * b for a, b in zip(r, rows[j])]
    return [r[size:] for r in rows]


def fit(pairs: list[tuple[Example, Vector]]):
    if len(pairs) < 48:
        raise ValueError(f"Winter Reference needs at least 48 complete training origins (got {len(pairs)})")
    cols = tuple(zip(*(ex.features for ex, _ in pairs)))
    centers = tuple(fmean(col) for col in cols)
    scales = tuple(max(1e-6, math.sqrt(fmean((value - mean) ** 2 for value in col))) for col, mean in zip(cols, centers))
    design = [(1.0, *((x - c) / s for x, c, s in zip(ex.features, centers, scales))) for ex, _ in pairs]
    design_cols = tuple(zip(*design))
    labels = tuple(zip(*(tuple(t - y for t, y in zip(label, ex.current)) for ex, label in pairs)))
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    matrix = [[dot(a, b) + (ALPHA if i == j and i != 0 else 0.0) for j, b in enumerate(design_cols)]
              for i, a in enumerate(design_cols)]
    rhs = [[dot(a, y) for y in labels] for a in design_cols]
    weights = tuple(zip(*solve(matrix, rhs)))

    def predict(ex: Example) -> Vector:
        x = (1.0, *((a - b) / s for a, b, s in zip(ex.features, centers, scales)))
        return tuple(min(high, max(low, y + dot(x, w)))
                     for y, w, (_, low, high) in zip(ex.current, weights, FRAMES))

    return predict


def evaluate(pairs: Iterable[tuple[Example | None, Vector | None]], predict) -> dict:
    n = 0
    periods: set[int] = set()
    coverage: Counter = Counter()
    stats = {model: [[0.0, 0.0, 0.0] for _ in TARGETS] for model in MODELS}
    for ex, actual in pairs:
        coverage["scheduled_origins"] += 1
        if ex is None:
            coverage["missing_historical_input"] += 1
        if actual is None:
            coverage["missing_target"] += 1
        if ex is None or actual is None:
            continue
        n += 1
        periods.add(ex.issue // DAY)
        blend = tuple((now + old) / 2 for now, old in zip(ex.current, ex.yesterday))
        for method, vec in zip(MODELS, (ex.current, ex.yesterday, blend, predict(ex)), strict=True):
            for accum, value, target in zip(stats[method], vec, actual, strict=True):
                error = value - target
                accum[0] += error ** 2
                accum[1] += abs(error)
                accum[2] += error
    coverage["common_origins"] = n
    coverage["distinct_issue_dates"] = len(periods)
    metrics = {method: {name: {"rmse": math.sqrt(sq / n), "mae": absolute / n, "bias": signed / n}
                        for name, (sq, absolute, signed) in zip(TARGETS, result)}
               for method, result in stats.items()} if n else None
    return {"coverage": dict(coverage), "metrics": metrics}


def run(root: Path, delays: list[int], stride_min: int) -> dict:
    metadata: dict = {}

    def load(directory: Path, file: Path, fields):
        dst = directory / file
        if not dst.exists() and file == Path("Weather.xlsx"):
            dst = directory.parent / file
        result, desc = read_xlsx(dst, fields)
        metadata[dst.relative_to(root).as_posix()] = desc
        return result

    winter, summer = root / WINTER, root / SUMMER
    wx_train = load(winter, Path("Weather.xlsx"), WEATHER_FIELDS)
    wx_test = load(summer, Path("Weather.xlsx"), WEATHER_FIELDS)
    train = load(winter, Path("reference/GreenhouseClimate.xlsx"), FRAMES)
    teams = {key: load(summer, Path(key) / "GreenhouseClimate.xlsx", FRAMES) for key in SUMMER_TEAMS}
    if max(max(train), max(wx_train)) >= min(min(t) for t in teams.values()):
        raise ValueError("Cannot certify chronological split: winter and summer overlap")
    stride = stride_min // 5
    results = []
    for delay_min in delays:
        for hours in HORIZONS:
            span, delay = hours * 12, delay_min // 5
            train_pairs = [(ex, y) for ex, y in sample(train, wx_train, span, delay, stride) if ex is not None and y is not None]
            predict = fit(train_pairs)
            scored = {team: evaluate(sample(climate, wx_test, span, delay, stride), predict) for team, climate in teams.items()}
            good = [d["metrics"] for d in scored.values() if d["metrics"] is not None]
            mean = (
                {model: {target: {m: fmean(d[model][target][m] for d in good) for m in ("rmse", "mae", "bias")}
                         for target in TARGETS} for model in MODELS}
                if good else None
            )
            results.append({"delay_min": delay_min, "horizon_h": hours, "train_origins": len(train_pairs),
                            "last_training_label": stamp(train_pairs[-1][0].target),
                            "team_count": len(good), "by_team": scored, "equal_team_mean": mean})
    return {"benchmark": "agc3_winter_reference_fit_summer_non_reference_forecast_candidate",
            "train": "winter Reference only",
            "test": list(teams),
            "horizon_from": "nominal issue timestamp, not latest observed timestamp; one-second Excel timestamp guard",
            "support": "exact 5-min lags after snapping only timestamps within one second; no interpolation; joint valid T/RH/PAR; no crop files",
            "lead_time_basis": "local workbook wall clock; same imposed availability lag for weather and climate",
            "future_inputs": "target wall-clock calendar only; no forecast weather product and no oracle",
            "ridge_penalty": ALPHA, "models": list(MODELS), "issue_stride_min": stride_min,
            "inputs": metadata, "results": results}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="AGC #3 parent containing experiment directories")
    parser.add_argument("--delay-min", type=int, action="append",
                        help="Assumed uniform observation lag in minutes; repeat to compare (default 0 and 10).")
    parser.add_argument("--stride-min", type=int, default=60, help="Issue stride minutes; default once per hour")
    args = parser.parse_args()
    delays = sorted(set(args.delay_min or [0, 10]))
    if any(d < 0 or d % 5 for d in delays) or args.stride_min <= 0 or args.stride_min % 5:
        parser.error("Delay and stride must be nonnegative/positive multiples of five minutes.")
    try:
        result = run(args.root, delays, args.stride_min)
    except (OSError, KeyError, ValueError) as err:
        parser.exit(2, f"Benchmark unavailable: {err}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
