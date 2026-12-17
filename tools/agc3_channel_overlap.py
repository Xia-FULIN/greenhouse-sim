"""Screen simultaneous AGC3 raw climate channels for non-independent traces.

This detects suspicious exact agreement, not a cause (possible shared sensor or
duplicated export). It never rewrites raw data or estimates a clock lag.
    python -m tools.agc3_channel_overlap
"""
from __future__ import annotations

import argparse
from itertools import combinations
import json
import sys

from tools.agc3_climate_candidate import PATHS
from tools.benchmark_four_editions import _f, _read_xlsx_dicts, agc3_grid_rows

RANGES = {"Tair": (8, 38), "Rhair": (15, 100), "CO2air": (250, 1800), "PARin": (20, 2500)}
EPSILON = 0.0001


def channel_overlap(a: dict, b: dict, lo: float, hi: float) -> dict:
    pairs = []
    for ts in a.keys() & b.keys():
        x, y = _f(a[ts]), _f(b[ts])
        if x is not None and y is not None and lo < x <= hi and lo < y <= hi:
            pairs.append((x, y))
    n = len(pairs)
    matched = sum(abs(x - y) <= EPSILON for x, y in pairs)
    nonconstant = (len({round(x, 4) for x, _ in pairs}) >= 10 and
                   len({round(y, 4) for _, y in pairs}) >= 10)
    return {"samples": n, "agreed": matched, "pct": 100.0 * matched / n if n else None,
            "screen_flag": n >= 96 and nonconstant and matched >= 0.8 * n}


def scan(path):
    data = {}
    for f in sorted(path.glob("*/GreenhouseClimate.xlsx")):
        rows = agc3_grid_rows(_read_xlsx_dicts(f), align=True)
        data[f.parent.name] = {col: {ts: r.get(col) for ts, r in rows} for col in RANGES}
    if len(data) != 6:
        raise ValueError(f"Expected six AGC3 compartments: {path}")
    return {f"{a} / {b}": {col: channel_overlap(data[a][col], data[b][col], *rng)
                            for col, rng in RANGES.items()}
            for a, b in combinations(sorted(data), 2)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("season", choices=("summer", "winter", "both"), nargs="?", default="both")
    args = parser.parse_args()
    seasons = PATHS if args.season == "both" else {args.season: PATHS[args.season]}
    j = {}
    for season, path in seasons.items():
        print(f"Scanning {season} ...", file=sys.stderr, flush=True)
        j[season] = scan(path)
    print(json.dumps(j, indent=2))


if __name__ == "__main__":
    main()
