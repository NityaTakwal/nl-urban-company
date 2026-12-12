"""Frame for pilot 3b (codebook.md, 'Targeted Reddit re-test'): service-request threads, domestic-employment-only threads excluded."""
import re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from collectors.common import *
from collectors.reddit import SERVICE_T, ASK

DOMESTIC = re.compile(r"maid|cook\b|house ?help|japa|didi|\bbai\b", re.I)
MIN_LEN = 60


def frame():
    """Return {thread_id: {"post": rec, "comments": [recs]}} for qualifying threads in the engine corpus."""
    eng = [r for r in read_jsonl(CLEAN / "engine_corpus.jsonl") if r["source"] == "reddit"]
    posts = {r["thread_id"]: r for r in eng if r["kind"] == "post"}
    out = {}
    for tid, p in posts.items():
        title = p.get("thread_title") or ""
        if not (SERVICE_T.search(title) and ASK.search(title + " " + p["text"][:400])):
            continue
        if not SERVICE_T.search(DOMESTIC.sub(" ", title)):
            continue
        out[tid] = {"post": p, "comments": [r for r in eng if r["thread_id"] == tid and r["kind"] == "comment" and r["length_chars"] >= MIN_LEN]}
    return out


if __name__ == "__main__":
    f = frame()
    sub = Counter((re.search(r"/r/([^/]+)", v["post"]["source_url"] or "") or [None, "?"])[1].lower() for v in f.values())
    print("qualifying threads:", len(f), "with >=1 comment>=60ch:", sum(1 for v in f.values() if v["comments"]))
    print("records (post + comments>=60ch):", sum(1 + len(v["comments"]) for v in f.values()))
    print("by subreddit:", sub.most_common())
    for v in list(f.values())[:15]:
        print(" -", (v["post"]["thread_title"] or "")[:90])
