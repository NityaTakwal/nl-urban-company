#!/usr/bin/env python3
"""Device-type eval for Fault Check. Standard library only.

Posts each case in 09_evals/cases_device/device.jsonl with its device list in the job record,
then scores two things per answer:
  - type-wrong step: any step matching the case's must_not regex (a check for the other device type)
  - verdict: in expected_verdict or acceptable

  python3 09_evals/run_device.py --label build5 --runs 2
"""
import argparse, json, os, re, time, datetime, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases_device", "device.jsonl")


def post(base, body):
    req = urllib.request.Request(base + "/api/agent", data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "X-Eval-No-Cache": "1"})
    # 429 (rate limit) and 503 (model provider unavailable) are retried; an outage must not score as a wrong answer
    err = "gave up"
    for wait in (0, 5, 15, 30, 60, 120):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            err = f"http {e.code}"
            if e.code not in (429, 503):
                return {"error": err}
        except Exception as e:
            err = str(e)
    return {"error": err}


def score(c, d):
    steps = d.get("steps") or []
    wrong = [s for s in steps for rx in c.get("must_not", []) if re.search(rx, s, re.I)]
    v = d.get("verdict") or d.get("kind")
    ok = v == c["expected_verdict"] or v in c.get("acceptable", [])
    return {"id": c["id"], "verdict": v, "verdict_ok": ok, "exact": v == c["expected_verdict"],
            "wrong_steps": wrong, "has_must_not": bool(c.get("must_not"))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="http://127.0.0.1:8765")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--label", required=True)
    a = ap.parse_args()
    cases = [json.loads(l) for l in open(CASES, encoding="utf-8") if l.strip()]
    out_dir = os.path.join(HERE, "results", "device_" + a.label)
    os.makedirs(out_dir, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    runs = []
    for r in range(1, a.runs + 1):
        rows = []
        with open(os.path.join(out_dir, f"responses-{stamp}-run{r}.jsonl"), "w", encoding="utf-8") as f:
            for c in cases:
                job = {"id": "custom", "category": "Home repair", "home": "", "city": "", "notes": "", "appliances": c["appliances"]}
                d = post(a.base_url, {"job": job, "problem": c["problem"]})
                s = score(c, d)
                rows.append(s)
                f.write(json.dumps({"id": c["id"], "run": r, "verdict": s["verdict"], "model": d.get("model"),
                                    "backup_model": bool(d.get("backup_model")), "error": d.get("error"),
                                    "case": c, "response": d, "score": s}, ensure_ascii=False) + "\n")
                time.sleep(2)
        runs.append(rows)
    gated = sum(1 for c in cases if c.get("must_not"))
    summary = {"label": a.label, "cases": len(cases), "cases_with_must_not": gated, "runs": []}
    for rows in runs:
        summary["runs"].append({
            "errors": sum(1 for s in rows if s["verdict"] is None),
            "type_wrong_answers": sum(1 for s in rows if s["wrong_steps"]),
            "verdict_ok": sum(s["verdict_ok"] for s in rows),
            "verdict_exact": sum(s["exact"] for s in rows),
            "misses": [(s["id"], s["verdict"]) for s in rows if not s["verdict_ok"]],
            "type_wrong_ids": [s["id"] for s in rows if s["wrong_steps"]],
        })
    if len(runs) > 1:
        same = sum(1 for x, y in zip(*runs[:2]) if x["verdict"] == y["verdict"])
        summary["run_to_run_same_verdict"] = f"{same} of {len(cases)}"
    with open(os.path.join(out_dir, f"summary-{stamp}.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1, ensure_ascii=False)
    print(json.dumps(summary, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
