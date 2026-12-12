"""Build the engine gold files from the owner's hand labels (golden_set/labels/engine_*.json, parsed by
golden_set/parse_labels.py). One labeller, a blind labelling tool, every field starting at the codebook default.
Writes 03_engine/data/golden/{test_gold,sample_gold,tuning_gold}.jsonl: one row per post, {"id", "labels"}.
Relevance is not stored; labels() in score_golden.py derives it from the gold fields.
Run: python3 03_engine/golden/build_gold.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "golden_set" / "labels"
OUT = ROOT / "03_engine" / "data" / "golden"
SETS = {"engine_heldback": "test_gold", "engine_coded": "sample_gold", "engine_tuning": "tuning_gold"}
ORDER = ["target_brand", "uc_use_shown", "topic", "post_type", "category", "city", "city_basis", "uc_tenure", "booking_episodes",
         "rebook_status", "lost_basis", "no_rebook_reason", "dissatisfaction_driver", "planned_vs_reactive", "need_trigger",
         "need_without_uc", "redo_warranty_refund", "same_pro_preference"]


def main():
    for src, dst in SETS.items():
        rows = []
        for r in json.load(open(SRC / f"{src}.json")):
            f = dict(r["fields"])
            if f["uc_use_shown"] == "true":
                f["uc_use_shown"] = True
            if not f["city"].strip():   # a blank city is the default: no city stated
                f["city"] = "unknown"
            rows.append({"id": r["id"], "labels": {k: f[k] for k in ORDER}})
        with open(OUT / f"{dst}.jsonl", "w") as fh:
            fh.writelines(json.dumps(x) + "\n" for x in rows)
        print(dst, len(rows))


if __name__ == "__main__":
    main()
