"""Paired AGC forecast scores on identical origins; diagnostics only.

Input JSON per route is a list of records with campaign, team, origin_slot
(5-min AGC slot), actual [degC, percent] and A or B [degC, percent].
The A file also supplies base, persistence, yesterday, half and target_rad.
Only target_rad stratification uses future observed data, never prediction.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from math import exp, isfinite, sqrt
from pathlib import Path
import random
from statistics import mean


MODES = ("base", "persistence", "yesterday", "half", "A", "B")
VARIABLES = ("T_C", "RH_pp", "AH_g_m3")
BLOCK_TICKS = 7 * 288


def state(values):
    t, rh = map(float, values)
    if not (isfinite(t) and isfinite(rh) and -80 < t < 90 and 0 <= rh <= 105):
        raise ValueError(f"Invalid T/RH: {values!r}")
    ah = 610.78 * exp(17.2694 * t / (t + 237.3)) * rh / 100 * 2.16679 / (t + 273.15)
    return t, rh, ah


def read_rows(path, required_modes):
    is_b = required_modes == ("B",)
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    if isinstance(raw, dict):
        raw = raw["per_origin_24h"]
    rows = {}
    for r in raw:
        if is_b and (r.get("B") is None or not r.get("B_active", True)):
            continue
        k = (r["campaign"], r["team"], int(r["origin_slot"]))
        if k in rows:
            raise ValueError(f"Duplicate origin: {k!r}")
        for m in (*required_modes, "actual"):
            state(r[m])
        rows[k] = r
    if not rows:
        raise ValueError(f"No origins: {path}")
    return rows


def error_rows(data, modes, axis):
    return [
        (k, {m: state(r[m])[axis] - state(r["actual"])[axis] for m in modes})
        for k, r in data.items()
    ]


def stats(data, modes):
    result = {}
    for axis, var in enumerate(VARIABLES):
        errors = error_rows(data, modes, axis)
        result[var] = {
            m: {"rmse": sqrt(mean(e[m] ** 2 for _, e in errors)),
                "bias": mean(e[m] for _, e in errors)}
            for m in modes
        }
    return result


def intervals(data, modes, replicates=2000):
    """Paired synchronized weekly block bootstrap, conditional on these teams."""
    chunks = defaultdict(list)
    for k in sorted(data):
        chunks[k[0], k[2] // BLOCK_TICKS].append(k)
    if len(chunks) < 4:
        return {"blocks": len(chunks), "note": "too few synchronized calendar-week blocks"}
    rng = random.Random(236)
    bins = list(chunks.values())
    draws = [rng.choices(range(len(bins)), k=len(bins)) for _ in range(replicates)]
    result = {"blocks": len(bins), "comparisons": {}}
    for axis, var in enumerate(VARIABLES):
        errors = dict(error_rows(data, modes, axis))
        sums = [{m: sum(errors[k][m] ** 2 for k in chunk) for m in modes} for chunk in bins]
        for new, old in (("A", "base"), ("B", "base"), ("B", "A"), ("A", "half"), ("B", "half")):
            if new not in modes or old not in modes:
                continue
            diffs = []
            for draw in draws:
                count = sum(len(bins[i]) for i in draw)
                diffs.append(sqrt(sum(sums[i][new] for i in draw) / count) -
                             sqrt(sum(sums[i][old] for i in draw) / count))
            diffs.sort()
            result["comparisons"].setdefault(f"{new}-{old}", {})[var] = [
                diffs[int(.025 * replicates)], diffs[min(replicates - 1, int(.975 * replicates))]
            ]
    return result


def report(data, modes, *, robust=False):
    selected = {"all": data}
    selected["bright_at_target_ge_350Wm2"] = {k: r for k, r in data.items() if r["target_rad"] >= 350}
    selected["dark_at_target_lt_5Wm2"] = {k: r for k, r in data.items() if r["target_rad"] < 5}
    return {
        "bins": {label: {"n": len(seq), "scores": stats(seq, modes)} for label, seq in selected.items() if seq},
        "teams": {t: {"n": len(seq), "scores": stats(seq, modes)}
                  for t in sorted({k[1] for k in data})
                  if (seq := {k: r for k, r in data.items() if k[1] == t})},
        **({"weekly_intervals": intervals(data, modes)} if robust else {}),
    }


def compare(a, b):
    if set(b) - set(a):
        raise ValueError(f"B has origins missing in A: {sorted(set(b) - set(a))[:5]}")
    for k in b:
        if a[k]["actual"] != b[k]["actual"]:
            raise ValueError(f"Conflicting truth for {k}: {a[k]['actual']} vs {b[k]['actual']}")
        if "base" in b[k] and max(abs(x-y) for x, y in zip(a[k]["base"], b[k]["base"])) > 1e-6:
            raise ValueError(f"Baseline disagreement at {k}")
    views = {"unified_all": {}, "paired_holdout": {}}
    for c in sorted({k[0] for k in a}):
        pack = {k: r for k, r in a.items() if k[0] == c}
        views["unified_all"][c] = report(pack, MODES[:-1], robust=True)
        both = {k: {**r, "B": b[k]["B"]} for k, r in pack.items() if k in b}
        if both:
            views["paired_holdout"][c] = report(both, MODES, robust=True)
    return views


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--a", type=Path, nargs="+", required=True)
    p.add_argument("--b", type=Path, required=True)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()
    a = {}
    for path in args.a:
        added = read_rows(path, MODES[:-1])
        if set(a) & set(added):
            p.error(f"Duplicate A origins in {path}")
        a.update(added)
    res = compare(a, read_rows(args.b, ("B",)))
    args.output.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
