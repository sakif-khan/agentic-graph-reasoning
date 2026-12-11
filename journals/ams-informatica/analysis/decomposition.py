"""What the run records can say about claim decomposition without labels.

The verifier's trace keeps the number of claims it decomposed at each firing,
but not the claims it accepted. So the precision and recall of decomposition
cannot be measured from the records. Two recall failures can be counted
exactly, because they need only the claim count and the emitted entities:

  * an answer that names entities while its draft yielded no claim at all,
    so that the layer checked none of them;
  * an answer that names more entities than its claims can cover, since a
    claim relates two entities and so covers at most two of them.

It also counts answers with fewer claims than named entities. A claim usually
links one answer entity to the topic, so those answers probably leave an entity
unchecked, but the count cannot prove it.

Read-only. It reads results/phase4/ and writes decomposition.json next to
itself. No model call and no database.

    python journals/ams-informatica/analysis/decomposition.py
"""
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUNS = ROOT / "results" / "phase4"
OUT = Path(__file__).with_suffix(".json")


def norm(s):
    """The scorer's normalisation, from scripts/score_test.py."""
    return unicodedata.normalize("NFKC", str(s)).strip().lower()


def main():
    out = {}
    for ds in ("webqsp", "cwq"):
        c = dict(questions=0, firings=0, claims=0, answered=0, hedged=0,
                 answered_no_claims=0, answered_no_claims_hit=0,
                 answered_uncoverable=0, answered_fewer_claims=0,
                 answered_fewer_claims_hit=0, hedged_no_claims=0)
        for line in open(RUNS / f"test_{ds}_agr.jsonl", encoding="utf-8"):
            r = json.loads(line)
            c["questions"] += 1
            fires = [t for t in r["trace"] if t.get("node") == "verifier"]
            c["firings"] += len(fires)
            c["claims"] += sum(int(t["n_claims"]) for t in fires)
            last = int(fires[-1]["n_claims"]) if fires else 0
            ents = r.get("answer_entities", [])
            hit = bool(set(map(norm, r["gold"])) & set(map(norm, ents)))
            if ents:
                c["answered"] += 1
                if last == 0:
                    c["answered_no_claims"] += 1
                    c["answered_no_claims_hit"] += hit
                if 2 * last < len(ents):
                    c["answered_uncoverable"] += 1
                if last < len(ents):
                    c["answered_fewer_claims"] += 1
                    c["answered_fewer_claims_hit"] += hit
            else:
                c["hedged"] += 1
                c["hedged_no_claims"] += last == 0
        out[ds] = c
    out["total"] = {k: out["webqsp"][k] + out["cwq"][k] for k in out["webqsp"]}

    OUT.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8",
                   newline="\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
