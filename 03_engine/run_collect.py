#!/usr/bin/env python3
"""End-to-end: python 03_engine/run_collect.py [--skip-collect] [--only play,appstore,reddit,youtube,reviewsites]
Collectors are idempotent (cached/overwritten, never duplicated); then clean -> split_pool -> volumes."""
import argparse, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
COLLECTORS = ["play", "appstore", "youtube", "reviewsites", "reddit"]   # reddit last: slowest (polite archive-API pacing)


def run(script):
    print(f"\n=== {script} ===", flush=True)
    r = subprocess.run([sys.executable, str(HERE / script)], cwd=ROOT)
    return r.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-collect", action="store_true", help="reuse existing data/raw/, only clean+split+volumes")
    ap.add_argument("--only", default=",".join(COLLECTORS))
    a = ap.parse_args()
    sys.path.insert(0, str(HERE))
    from collectors.common import load_env
    load_env()                                   # creates AUTHOR_SALT in .env if missing (gitignored)
    if not a.skip_collect:
        for c in a.only.split(","):
            rc = run(f"collectors/{c}.py")
            if rc:
                print(f"[run_collect] collector {c} exited {rc}; continuing (recorded as failed in source_register)", flush=True)
    for step in ("clean.py", "split_pool.py", "volumes.py"):
        if run(step):
            sys.exit(f"{step} failed")
    print("\nDone: 03_engine/data/clean/{corpus,engine_corpus,persona_pool}.jsonl and 03_engine/volumes.md")


if __name__ == "__main__":
    main()
