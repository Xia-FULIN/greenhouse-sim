"""Reproducible four-edition AGC harvest endpoint baselines.

Reads versioned dashboard JSONs, prints report JSON, makes no production edits.
    python -B tools/agc_full_yield_benchmark.py

Primary comparison applies the same observed harvest endpoints to everyone,
holds Reference out of *scoring* (Reference remains a calibration/benchmark
input), and excludes AGC3 summer Monday Lettuce from every strict method given
the raw trace overlap. This is retrospective, not a forecast or live strategy
test. The WUR 250 g/head lettuce target and winter→summer Reference only are
separate genuinely prospective-information *constants*, not fitted forecasts.
The fixed 50/50 shrinkage doesn't use target outcomes to fit a blend weight;
it is a research sensitivity, not a new physiology parameter or default.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations
import json
import math
from pathlib import Path
from statistics import mean


ROOT = Path(__file__).resolve().parents[1]
NOTES = {
    "agc1": ("Dry-fruit accumulator / 0.038 / 1000; release Total_Prod_cum is cumulative A+B; retain release kg/m² basis.",
             "Log actual stem density, pruning, topping, graded fruit count/weight and dose/drain. Current historical loader uses a fixed stem density and growth is a proxy."),
    "agc2": ("Dry-fruit accumulator / 0.082 / 1000; observed sum of A+B; release masses divided by 62.5 m² production area.",
             "Track truss age/load, area basis, head counts, grade/soluble solids, dry fraction, and separately root-zone EC/water uptake; evaluate daily and endpoint harvest."),
    "agc3_winter": ("(Structural + nonstructural dry g/head) / dry fraction; observed mean accepted Final Harvest head samples.",
                    "Measured canopy intercepted light per head, repeated paired fresh/dry weights, recorded density changes, NFT chemistry and quality flags to separate dry gain and hydration."),
    "agc3_summer": ("(Structural + nonstructural dry g/head) / dry fraction; observed mean accepted Final Harvest head samples; strict cohort excludes Monday Lettuce.",
                    "Reconcile raw sensor assignment first; acquire independent true PPFD, lamp power and summer optics along with paired fresh/dry samples, before rerunning transfer."),
    "agc4": ("Mature red fresh g/pot = (dry fruit g/pot / 0.068) × GDD-dependent ripe fraction; not artifact total fruit mass/m².",
             "Use actual planting/re-spacing and paired green/red fruit masses per pot through harvest; distinguish nutrient/water effects from dry fraction and fruit ripening."),
}


@dataclass(frozen=True)
class Campaign:
    key: str
    file: str
    unit: str
    pred: str
    obs: str
    excluded: tuple[str, ...] = ()


CAMPAIGNS = (
    Campaign("agc1", "agc1_full_cycle.json", "kg/m² release", "yield_m2", "yield_act"),
    Campaign("agc2", "agc2_full_cycle.json", "kg/m² production", "yield_m2", "yield_act"),
    Campaign("agc3_winter", "agc3_exp1_full_cycle.json", "g/head", "yield_m2", "yield_act"),
    Campaign("agc3_summer", "agc3_exp2_full_cycle.json", "g/head", "yield_m2", "yield_act", ("monday-lettuce",)),
    Campaign("agc4", "six_teams_full_cycle.json", "g ripe fruit/pot", "fw_pot", "red_fw_pot"),
)


def rounded(x):
    return round(x, 4) if x is not None else None


def ranks(values):
    """One-based ranks, with ties assigned their mean rank."""
    order = sorted(range(len(values)), key=values.__getitem__)
    rr = [0.] * len(values)
    left = 0
    while left < len(order):
        end = left + 1
        while end < len(order) and values[order[left]] == values[order[end]]:
            end += 1
        for i in order[left:end]:
            rr[i] = .5 * (left + end + 1)
        left = end
    return rr


def evaluate(actual, predicted):
    obs = list(actual.values())
    pred = [predicted[k] for k in actual]
    err = [p - a for p, a in zip(pred, obs)]
    ra, rp = ranks(obs), ranks(pred)
    mid = (len(obs) + 1) * .5
    cov = sum((p - mid) * (a - mid) for a, p in zip(ra, rp))
    scale = math.sqrt(sum((a - mid) ** 2 for a in ra) * sum((p - mid) ** 2 for p in rp))
    comparisons = [(i, j) for i, j in combinations(range(len(obs)), 2) if obs[i] != obs[j]]
    matched = sum(.5 if pred[i] == pred[j] else float((pred[i] - pred[j]) * (obs[i] - obs[j]) > 0)
                  for i, j in comparisons)
    return {
        "n": len(obs),
        "mae": rounded(mean(abs(v) for v in err)),
        "rmse": rounded(math.sqrt(mean(v * v for v in err))),
        "bias_pred_minus_observed": rounded(mean(err)),
        "mape_pct": rounded(100 * mean(abs(v) / a for v, a in zip(err, obs))),
        "wape_pct": rounded(100 * sum(abs(v) for v in err) / sum(obs)),
        "spearman": rounded(cov / scale) if scale else None,
        "pairwise_rank_score": rounded(matched / len(comparisons)) if comparisons else None,
        "predicted_top": [k for k in actual if predicted[k] == max(pred)],
        "observed_top": [k for k in actual if actual[k] == max(obs)],
    }


def load(camp, directory):
    data = (directory / camp.file).read_bytes()
    obj = json.loads(data)
    teams = obj["teams"]
    ref_name = obj["meta"]["calibration_team"].casefold()
    selection = [key for key, team in teams.items()
                 if key.casefold() == ref_name or team["name"].casefold() == ref_name]
    if len(selection) != 1 or len(teams) != 6 or not set(camp.excluded).issubset(teams):
        raise ValueError(f"{camp.key}: expected six original teams, one metadata-matched Reference and known audit exclusions")
    endpoints = {}
    for key, team in teams.items():
        last = team["series"][-1]
        target = float(team["official_harvest"][camp.obs])
        prediction = float(last[camp.pred])
        if not (math.isfinite(target) and target > 0 and math.isfinite(prediction) and prediction >= 0 and team["days"] > 0):
            raise ValueError(f"{camp.key}: invalid endpoint, {key}")
        endpoints[key] = {
            "team": team["name"], "start": team["start"], "end": team["end"],
            "last_saved_ts": last["ts"], "artifact_elapsed_days": team["days"],
            "observed": target, "packaged_model": prediction, "coverage": team.get("coverage"),
        }
    ref_key = selection[0]
    return obj["meta"].get("mode"), sha256(data).hexdigest(), ref_key, endpoints


def benchmark(directory):
    reports = {}
    prior_winter = None
    for camp in CAMPAIGNS:
        runtime, digest, ref_key, points = load(camp, directory)
        ref = points[ref_key]
        keys = [key for key in points if key != ref_key and key not in camp.excluded]
        accepted = {key: points[key]["observed"] for key in keys}
        target_fresh = camp.key.startswith("agc3")
        if camp.key == "agc3_winter":
            prior_winter = ref["observed"]
        for key, team in points.items():
            y_model = team["packaged_model"]
            y_ref = ref["observed"]
            mix = (y_model + y_ref) * .5
            variants = {
                "packaged_model": y_model,
                "same_campaign_reference_constant_retrospective": y_ref,
                "reference_duration_scaled_retrospective": y_ref * team["artifact_elapsed_days"] / ref["artifact_elapsed_days"],
                "fixed_half_model_half_reference_retrospective": mix,
            }
            if target_fresh:
                variants["wur_preannounced_250g_target_constant"] = 250.0
            if camp.key == "agc3_summer":
                variants["prior_winter_reference_constant_available_at_planting"] = prior_winter
            team.update(
                scored=key in keys,
                reason_excluded="Reference calibration/constant input" if key == ref_key else
                "summer Monday raw T/RH/CO2/PAR overlap with Reference; cause unverified" if key in camp.excluded else None,
                predictions=variants,
                signed_error_pred_minus_obs={k: rounded(v - team["observed"]) for k, v in variants.items()},
            )
        names = list(points[ref_key]["predictions"])
        reports[camp.key] = {
            "artifact": camp.file, "sha256": digest, "mode_original": runtime, "unit": camp.unit,
            "reference_key": ref_key, "stricter_nonindependent_exclusions": list(camp.excluded),
            "yield_semantics": NOTES[camp.key][0], "next_mechanism_test": NOTES[camp.key][1],
            "scores": {m: evaluate(accepted, {k: points[k]["predictions"][m] for k in keys}) for m in names},
            "teams": points,
        }
    return {
        "method": {
            "frozen_artifacts": "Use saved model values at each team's final recorded replay row, not counterfactual harvest times.",
            "same_campaign_reference": "Measured terminal outcome is retrospective; its time availability can be later than a heldout team's harvest.",
            "duration_scaled": "Linear scaling by rounded artifact elapsed days is a stress-test heuristic, not assumed physiological truth; target actual end date known retrospectively.",
            "fixed_blend": "One fixed numerical midpoint, no heldout fit; same within-campaign model rank by monotonicity. Both constituent inputs are retrospective.",
            "known_at_planting": "WUR 250 g/head was a target, not a model; previous winter Reference actual is a genuinely prior constant for summer only, additionally assuming access to that completed cycle.",
            "what_holdout_means": "Reference excluded from evaluation, not necessarily from model training. Non-Reference outcomes never set a constant or blend weight.",
            "timing_and_confounding": "Historic measured actions, actual density, known end date and sometimes observed CO₂; some same-team histories and facility traits shared. No claim of live forecast, causality, universal parameters or non-Reference recalibration.",
            "cohort": "Count campaigns as five, with 5+5+5+4+5 heldout teams. Monday only excluded in summer because of verified raw trace overlap; no cause assigned.",
            "score": "No cross-crop physical MAE pooling. MAPE = mean absolute individual percentage error. Pairwise rank: actual ties excluded; prediction ties half-credit. Undefined Spearman for rankless constants.",
            "sources": {
                "agc1": "https://www.mdpi.com/1424-8220/19/8/1807",
                "agc2": "https://www.mdpi.com/1424-8220/20/22/6430",
                "agc3": "https://www.mdpi.com/1424-8220/23/6/2929",
                "agc4": "https://www.mdpi.com/1424-8220/25/14/4321",
                "local_channel_audit": "docs/reports/agc3_channel_overlap_20261217.json",
            },
        },
        "heldout_count": sum(len(c["teams"]) - 1 - len(c["stricter_nonindependent_exclusions"]) for c in reports.values()),
        "campaigns": reports,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifacts", type=Path, default=ROOT / "docs/site/vendor")
    parser.add_argument("--output", type=Path, help="Optional new JSON report path; existing files are not overwritten.")
    args = parser.parse_args()
    result = json.dumps(benchmark(args.artifacts), ensure_ascii=True, indent=2)
    if args.output:
        with args.output.open("x", encoding="utf-8") as f:
            f.write(result + "\n")
    else:
        print(result)


if __name__ == "__main__":
    main()
