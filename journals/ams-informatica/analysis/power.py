"""Interval and power arithmetic for the Tier-2 judge and the ablations.

Everything here is computed from counts already in the paper: the Tier-2
supported counts out of 60 per cell, and the discordant pairs of each ablation
against the reference. The discordant pairs are recounted from the run records
so that the counts and the arithmetic come from one place.

Read-only. It reads results/phase4/ and writes power.json next to itself. No
model call and no database.

    python journals/ams-informatica/analysis/power.py
"""
import json
import unicodedata
from math import comb, sqrt
from pathlib import Path

from scipy.stats import beta, norm as normal

ROOT = Path(__file__).resolve().parents[3]
RUNS = ROOT / "results" / "phase4"
OUT = Path(__file__).with_suffix(".json")
ALPHA, POWER = 0.05, 0.80

TIER2 = json.load(open(RUNS / "thesis_numbers.json", encoding="utf-8"))[
    "groundedness_tier2_judge"]
CONDITIONS = ["noplanner", "nobacktrack", "noverifier", "embonly"]


def norm(s):
    """The scorer's normalisation, from scripts/score_test.py."""
    return unicodedata.normalize("NFKC", str(s)).strip().lower()


def clopper_pearson(k, n, a=ALPHA):
    lo = 0.0 if k == 0 else beta.ppf(a / 2, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(1 - a / 2, k + 1, n - k)
    return lo, hi


def mcnemar_p(b, c):
    """Exact two-sided McNemar test on b and c discordant pairs."""
    n, k = b + c, min(b, c)
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def rejection_region(n):
    """The splits of n discordant pairs that the exact test rejects."""
    return [k for k in range(n + 1) if mcnemar_p(k, n - k) <= ALPHA]


def smallest_imbalance(n):
    """The smallest |b - c| that the exact test calls significant."""
    region = rejection_region(n)
    return min(abs(2 * k - n) for k in region) if region else None


def exact_power(n, ratio):
    """Power of the exact test with n discordant pairs at a true ratio."""
    p = ratio / (1 + ratio)
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k)
               for k in rejection_region(n))


def pairs_for_power(ratio, power=POWER, start=2, stop=400):
    """The smallest n at which the exact test first reaches this power.

    The exact test's power saws up and down with n, so it can dip below the
    target again for a few larger n before it stays above it.
    """
    for n in range(start, stop):
        if exact_power(n, ratio) >= power:
            return n
    return None


def ratio_for_power(n, power=POWER):
    """The smallest true ratio, in steps of 0.1, detected with this power."""
    r = 1.0
    while r < 50:
        if exact_power(n, r) >= power:
            return round(r, 1)
        r += 0.1
    return None


def hits(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        out[r["qid"]] = bool(set(map(norm, r["gold"]))
                             & set(map(norm, r.get("answer_entities", []))))
    return out


def main():
    out = {"tier2": {}, "ablations": {}}

    halfwidths = []
    for run, v in TIER2.items():
        if run.startswith("_"):
            continue
        k, n = v["supported"], v["sampled"]
        lo, hi = clopper_pearson(k, n)
        out["tier2"][run] = {"supported": k, "sampled": n,
                             "share": round(k / n, 4),
                             "ci95_exact": [round(lo, 4), round(hi, 4)],
                             "width_points": round(100 * (hi - lo), 1)}
        halfwidths.append(100 * (hi - lo) / 2)
    out["tier2_halfwidth_points_range"] = [round(min(halfwidths), 1),
                                           round(max(halfwidths), 1)]
    z = normal.ppf(1 - ALPHA / 2) + normal.ppf(POWER)
    n = 60
    out["tier2_detectable_difference_at_n60_p05"] = round(
        z * sqrt(2 * 0.25 / n), 4)
    out["tier2_n_per_cell_for_5_points_p05"] = round(
        (z / 0.05) ** 2 * 2 * 0.25)

    for ds in ("webqsp", "cwq"):
        base = RUNS / "ablations" / f"test_{ds}_half_abl_full.jsonl"
        ref = hits(base)
        union = set()
        for cond in CONDITIONS:
            abl = hits(RUNS / "ablations" / f"test_{ds}_half_abl_{cond}.jsonl")
            b = sum(ref[q] and not abl[q] for q in ref)
            c = sum(abl[q] and not ref[q] for q in ref)
            union |= {q for q in ref if ref[q] != abl[q]}
            m = b + c
            imb = smallest_imbalance(m)
            out["ablations"][f"{ds}/{cond}"] = {
                "questions": len(ref),
                "reference_only": b, "ablation_only": c, "discordant": m,
                "p_exact": mcnemar_p(b, c),
                "smallest_significant_imbalance": imb,
                "smallest_significant_imbalance_points": (
                    None if imb is None else round(100 * imb / len(ref), 2)),
                "power_at_2to1": round(exact_power(m, 2.0), 3),
                "ratio_for_80pct_power": ratio_for_power(m),
            }
        out["ablations"][f"{ds}/union_of_discordant"] = len(union)
    out["discordant_pairs_for_80pct_power_at_2to1"] = pairs_for_power(2.0)

    OUT.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8",
                   newline="\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
