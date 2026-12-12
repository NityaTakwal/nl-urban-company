"""Public review/complaint sites: check robots.txt FIRST and record the verdict; fetch nothing unless clearly allowed.
Policy: skip if robots.txt is unreachable/blocked (403 bot wall), disallows our UA, or carries Content-Signal
restrictions on AI use (corpus is later LLM-tagged), since terms are then not clearly permissive.
Writes data/raw/reviewsites/robots_verdicts.json. No review text is collected from skipped sites (0 records).
"""
import sys, re
from pathlib import Path
import urllib.robotparser as rp
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collectors.common import *

SITES = {
    "trustpilot": ("https://www.trustpilot.com", "/review/www.urbancompany.com"),
    "consumercomplaints_in": ("https://www.consumercomplaints.in", "/search/urban-company"),
    "mouthshut": ("https://www.mouthshut.com", "/product-reviews/Urban-Company-reviews-925915123"),
}


def main():
    out = {}
    for name, (base, path) in SITES.items():
        r = get(base + "/robots.txt", retries=2)
        v = {"site": base, "robots_url": base + "/robots.txt", "checked_at": NOW(), "records": 0}
        if r is None or r.status_code != 200:
            v |= {"robots_status": getattr(r, "status_code", None), "verdict": "SKIPPED: robots.txt not retrievable (bot wall / 403); access permission cannot be established"}
        else:
            txt = r.text
            pr = rp.RobotFileParser(); pr.parse(txt.splitlines())
            allowed = pr.can_fetch(UA, base + path)
            sig = re.findall(r"(?im)^Content-Signal:\s*(.+)$", txt)
            v |= {"robots_status": 200, "robots_allows_path_for_generic_ua": allowed, "content_signals": sig}
            restricted = any(re.search(r"(ai-train|ai-input|use)\s*=\s*(no|reference)", s) for s in sig)
            if not allowed:
                v["verdict"] = "SKIPPED: robots.txt disallows"
            elif restricted:
                v["verdict"] = "SKIPPED: robots.txt allows generic crawling but carries Content-Signal restricting AI use (ai-train=no, use=reference); corpus is LLM-processed, so terms unclear"
            else:
                v["verdict"] = "robots allows; collector not implemented (no UC page URL verified)"
        out[name] = v
        log("reviewsites", f"{name}: {v['verdict']}")
    d = RAW / "reviewsites"; d.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(d / "robots_verdicts.json", "w"), indent=1)


if __name__ == "__main__":
    main()
