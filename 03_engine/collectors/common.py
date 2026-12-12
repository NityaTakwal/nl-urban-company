"""Shared plumbing for all collectors. Paths are repo-relative (derived from __file__)."""
import truststore
truststore.inject_into_ssl()  # use OS trust store (some hosts sit behind a TLS-intercepting proxy); never verify=False

import json, os, re, secrets, time, datetime as dt
from pathlib import Path
import requests

ENGINE = Path(__file__).resolve().parent.parent          # 03_engine/
ROOT = ENGINE.parent                                     # repo root
RAW = ENGINE / "data" / "raw"
CLEAN = ENGINE / "data" / "clean"
UA = "nl-uc-research/1.0 (independent product research; polite low-rate collector)"
HEADERS = {"User-Agent": UA}
WINDOW_START = "2024-11-01"   # ~24 months back from collection date
NOW = lambda: dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_env():
    from dotenv import load_dotenv
    env = ROOT / ".env"
    if env.exists():
        load_dotenv(env)
    if not os.environ.get("AUTHOR_SALT"):
        salt = secrets.token_hex(16)
        with open(env, "a") as f:            # append only; never rewrite/print .env
            f.write(f"\n# author-hash salt (generated; do not commit)\nAUTHOR_SALT={salt}\n")
        os.environ["AUTHOR_SALT"] = salt


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def get(url, params=None, retries=5, timeout=60, ok=(200,), sleep=1.0, **kw):
    """GET with exponential backoff; honours 429. Returns Response or None."""
    last = None
    for i in range(retries):
        try:
            r = requests.get(url, params=params, headers=kw.pop("headers", HEADERS), timeout=timeout, **kw)
            last = r
            if r.status_code in ok:
                time.sleep(sleep)
                return r
            if r.status_code == 429:
                time.sleep(min(60, 8 * (i + 1)))
                continue
            if r.status_code in (404, 403, 410, 422, 400):
                return r
            time.sleep(2 ** i)
        except requests.RequestException:
            time.sleep(2 ** i)
    return last


def write_jsonl(path, rows):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    n = 0
    with open(tmp, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, default=str) + "\n"); n += 1
    tmp.replace(path)                         # atomic: reruns overwrite, never duplicate
    return n


def read_jsonl(path):
    path = Path(path)
    if not path.exists():
        return []
    with open(path) as f:
        return [json.loads(l) for l in f if l.strip()]


def log(src, msg):
    print(f"[{src}] {msg}", flush=True)
