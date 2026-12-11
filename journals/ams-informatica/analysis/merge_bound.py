"""A lower bound on entities merged by name in the AGR environment.

The Reasoning-on-Graphs distribution keys entities by name, so distinct
Freebase entities that share a name become one node. The identifiers are gone,
so the true number of merges cannot be recovered. This script counts the named
nodes that must hold at least two entities, because they are the subject of
edges from two types that no single entity can hold at once: a person, a place,
and a creative work. A merge of two people, two places, or two works is
invisible to this test, so the count is a lower bound.

It then counts how often the test questions and AGR's main runs meet such a
node, and it checks the failure census for failures whose note names a
same-name mix-up.

Read-only. It reads data/ and results/phase4/ and writes merge_bound.json next
to itself. No model call and no database.

    python journals/ams-informatica/analysis/merge_bound.py
"""
import gzip
import json
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data"
RUNS = ROOT / "results" / "phase4"
OUT = Path(__file__).with_suffix(".json")

# The subject type of a Freebase predicate is everything before its last dot,
# so people.person.place_of_birth has the subject type people.person.
CLASSES = {
    "people.person": "person",
    "location.location": "place",
    "film.film": "work",
    "tv.tv_program": "work",
    "book.book": "work",
    "book.written_work": "work",
    "music.album": "work",
    "music.recording": "work",
    "music.composition": "work",
    "theater.play": "work",
}

# Census rows whose note names a same-name mix-up. Each is checked below
# against the label files, which hold the hand-written notes.
CENSUS_SAME_NAME = {
    "webqsp": ["WebQTest-1367", "WebQTest-59"],
    "cwq": ["WebQTrn-2859_37bf80e89387cf09fca66eb7915a52b0",
            "WebQTrn-60_7abf3620549d6d7aaf194ce37a34bbd8"],
}
CASE_NAMES = ["Glastonbury", "Annie", "Francis Bacon", "Carlos Tavares"]


def norm(s):
    """The scorer's normalisation, from scripts/score_test.py."""
    return unicodedata.normalize("NFKC", str(s)).strip().lower()


def load_graph():
    nodes = pd.read_csv(DATA / "nodes.csv.gz", dtype=str,
                        keep_default_na=False, na_filter=False)
    nodes.columns = ["id", "name", "is_cvt", "label"]
    nodes["id"] = nodes["id"].astype("int64")
    named = nodes[nodes["is_cvt"] == "false"]
    rels = pd.read_csv(DATA / "rels.csv.gz", usecols=[":START_ID", "fb_name"],
                       dtype={":START_ID": "int64", "fb_name": "category"},
                       keep_default_na=False, na_filter=False)
    rels.columns = ["start", "fb_name"]
    return nodes, named, rels


def subject_classes(rels, named_ids):
    """Map each named node to the classes it is the subject of."""
    cats = rels["fb_name"].cat.categories
    typ = {c: c.rsplit(".", 1)[0] for c in cats}
    cls = rels["fb_name"].map(lambda c: CLASSES.get(typ[c], "")).astype(str)
    sub = pd.DataFrame({"start": rels["start"], "cls": cls})
    sub = sub[(sub["cls"] != "") & sub["start"].isin(named_ids)]
    sub = sub.drop_duplicates()
    by_node = sub.groupby("start")["cls"].agg(lambda s: tuple(sorted(s)))
    return by_node


def subject_types(rels, node_id, top=8):
    sel = rels.loc[rels["start"] == node_id, "fb_name"].astype(str)
    return Counter(t.rsplit(".", 1)[0] for t in sel).most_common(top)


def main():
    nodes, named, rels = load_graph()
    out = {"nodes": int(len(nodes)), "named_nodes": int(len(named)),
           "triples": int(len(rels))}

    dup = named["name"].duplicated(keep=False)
    out["named_nodes_sharing_a_name_string"] = int(dup.sum())
    name_to_id = dict(zip(named["name"], named["id"]))

    by_node = subject_classes(rels, set(named["id"]))
    out["named_nodes_typed_by_subject_edges"] = int(len(by_node))
    flagged = {n for n, c in by_node.items() if len(c) >= 2}
    out["flagged_nodes"] = len(flagged)
    out["flagged_share_of_named"] = round(len(flagged) / len(named), 6)
    out["flagged_share_of_typed"] = round(len(flagged) / len(by_node), 6)
    out["flagged_by_class_set"] = {
        "+".join(c): int(k) for c, k in
        Counter(by_node[n] for n in flagged).most_common()}

    id_to_name = dict(zip(named["id"], named["name"]))
    out["census_case_nodes"] = {}
    for name in CASE_NAMES:
        nid = name_to_id.get(name)
        out["census_case_nodes"][name] = None if nid is None else {
            "id": int(nid), "classes": list(by_node.get(nid, ())),
            "flagged": nid in flagged,
            "top_subject_types": subject_types(rels, nid)}

    exposure = {}
    for ds in ("webqsp", "cwq"):
        qs = json.load(open(RUNS / f"test_{ds}.json", encoding="utf-8"))
        topic_flag, gold_flag, either = set(), set(), set()
        for q in qs:
            t = {name_to_id.get(n) for n in q["gold_q_entities"]} - {None}
            g = {name_to_id.get(n) for n in q["answers"]} - {None}
            if t & flagged:
                topic_flag.add(q["qid"])
            if g & flagged:
                gold_flag.add(q["qid"])
            if (t | g) & flagged:
                either.add(q["qid"])

        touched = defaultdict(set)
        with open(RUNS / f"test_{ds}_agr_tools.jsonl", encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                if r["tool"] in ("get_relations", "get_neighbors"):
                    touched[r["qid"]].add(int(r["args"]["id"]))
        expanded = {q for q, ids in touched.items() if ids & flagged}

        hits = 0
        ans_flag, ans_flag_hit = set(), set()
        with open(RUNS / f"test_{ds}_agr.jsonl", encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                pred = r.get("answer_entities", [])
                hit = bool(set(map(norm, r["gold"])) & set(map(norm, pred)))
                hits += hit
                ids = {name_to_id.get(n) for n in pred} - {None}
                if ids & flagged:
                    ans_flag.add(r["qid"])
                    if hit:
                        ans_flag_hit.add(r["qid"])

        labels = pd.read_csv(RUNS / f"labels_{ds}.csv", dtype=str,
                             keep_default_na=False)
        notes = dict(zip(labels["qid"], labels["note"]))
        census = {qid: notes[qid] for qid in CENSUS_SAME_NAME[ds]}

        exposure[ds] = {
            "questions": len(qs),
            "agr_hits_recomputed": hits,
            "topic_entity_flagged": len(topic_flag),
            "gold_answer_flagged": len(gold_flag),
            "topic_or_gold_flagged": len(either),
            "agr_expanded_a_flagged_node": len(expanded),
            "agr_answer_names_flagged_node": len(ans_flag),
            "agr_answer_names_flagged_node_and_hit": len(ans_flag_hit),
            "census_same_name_rows": census,
        }
    out["exposure"] = exposure

    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n",
                   encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
