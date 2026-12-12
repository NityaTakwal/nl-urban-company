"""LLM name-detection pass (round 3). Asks gemini-3.5-flash-lite which exact substrings of each record are names of
private individuals (customers, service professionals, family, staff, support agents). Records and unique thread titles are
batched (<=20 items or ~9k chars per call) and run on a thread pool; call_json caches every response on disk by prompt hash
and paces requests by env LLM_RPM, so a re-run is resumable and free for batches already done.
Output (gitignored): data/clean/llm_names.jsonl, one line per item {key, names}; key is a record id or "T:<thread_title>".
Run: LLM_RPM=300 .venv/bin/python 03_engine/redact_llm.py [--limit N]   (prints counts only)"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collectors.common import CLEAN, read_jsonl
from tagging.llm import call_json

MODEL = os.environ.get("NAMES_MODEL", "gemini-3.5-flash-lite")   # remaining records after the Gemini cap: NAMES_MODEL=gpt-5.4-nano
OUT = CLEAN / "llm_names.jsonl"
MAX_ITEMS, MAX_CHARS, WORKERS = 20, 9000, 8

SYSTEM = """You find personal names in short public posts about Indian home services (reviews, Reddit, YouTube comments; English, Hindi, Hinglish, other Indian languages in Latin script).
Task: for each item return the names of PRIVATE INDIVIDUALS: customers, service professionals/technicians/beauticians/maids, family members, neighbours, company staff, support agents, managers.
Return each name as an EXACT substring of the item text, in its original spelling and case, without honorifics or role words (give "Ramesh", not "Ramesh bhaiya"; "technician Suresh" -> "Suresh"). Include lowercase and misspelt names. First names alone count. Multi-word full names stay one string.
Do NOT return: brands, companies, apps, products, places, cities, public figures (politicians, celebrities, founders), deities, festivals, common words, honorifics alone (bhaiya, didi, ji, anna, garu, sir, madam, uncle, aunty).
Input is a JSON list of {"id": n, "text": ...}. Output JSON only: {"results": [{"id": n, "names": [..]}, ...]} with one entry per input id, names [] when none.
Examples:
text "Suresh bhaiya came on time but the other guy rahul was rude" -> ["Suresh","rahul"]
text "Called support, spoke to Priya from customer care, she hung up. UC is a scam, Modi should act" -> ["Priya"]
text "technician Kiran garu did a great job, thanks to Lakshmi madam for booking. Bangalore, Urban Company" -> ["Kiran","Lakshmi"]
text "didi ne kaam acha kiya, meena ji ka number diya tha" -> ["meena"]
text "Worst AC service in Pune, Daikin unit still leaking" -> []"""


def batches(items):
    cur, n = [], 0
    for it in items:
        if cur and (len(cur) >= MAX_ITEMS or n + len(it[1]) > MAX_CHARS):
            yield cur
            cur, n = [], 0
        cur.append(it)
        n += len(it[1])
    if cur:
        yield cur


def run_batch(b):
    user = json.dumps([{"id": i, "text": t} for i, (_, t) in enumerate(b)], ensure_ascii=False)
    out, meta = call_json(MODEL, SYSTEM, user, retries=8)
    got = {}
    for e in out.get("results", []) if isinstance(out, dict) else []:
        try:
            got[int(e["id"])] = [n for n in e.get("names", []) if isinstance(n, str)]
        except (KeyError, TypeError, ValueError):
            pass
    res = []
    for i, (key, text) in enumerate(b):
        names = sorted({n.strip() for n in got.get(i, []) if len(n.strip()) >= 2 and n.strip().lower() in text.lower()})
        res.append({"key": key, "names": names, "model": MODEL})
    return res, meta


def safe_batch(b):
    """A batch that still fails after retries is skipped (left out of the output) so a re-run picks it up."""
    try:
        return run_batch(b)
    except Exception as e:
        print("batch failed:", str(e)[:80])
        return None, None


def items_for(rows):
    seen, items = set(), [(r["id"], r["text"]) for r in rows]
    for r in rows:
        t = r.get("thread_title")
        if t and t not in seen:
            seen.add(t)
            items.append(("T:" + t, t))
    return items


def run(items, out=OUT, limit=None):
    done = {json.loads(l)["key"] for l in open(out)} if out.exists() else set()
    todo = [it for it in items if it[0] not in done]
    bs = list(batches(todo))[:limit]
    calls = cached = failed = 0
    with ThreadPoolExecutor(WORKERS) as ex, open(out, "a", encoding="utf-8") as fh:
        for res, meta in ex.map(safe_batch, bs):
            if res is None:
                failed += 1
                continue
            calls += 1
            cached += meta["cached"]
            for r in res:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
            fh.flush()
    print(f"{len(todo)} items in {len(bs)} batches; {calls - cached} live calls, {cached} cached, {failed} failed (re-run to retry)")


def load_names(path=OUT):
    return {d["key"]: d["names"] for d in map(json.loads, open(path, encoding="utf-8"))} if Path(path).exists() else {}


if __name__ == "__main__":
    os.environ.setdefault("LLM_RPM", "300")
    lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    run(items_for(read_jsonl(CLEAN / "engine_corpus.jsonl")), limit=lim)
