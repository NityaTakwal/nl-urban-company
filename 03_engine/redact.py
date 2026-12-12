"""Name-redaction tier (M8): masks person names in corpus text before any text leaves the engine.
Two passes: spaCy en_core_web_sm PERSON entities, then rules for Indian address forms the model misses
("<Name> bhaiya", "technician <Name>", "Mr <Name>"). Brand, city and service words are never masked.
Phones, emails and handles were already stripped in clean.py.
Order of operations (final mask = union of 1 and 2, then 3):
  1. rules + spaCy: PERSON entities, Title-case rules, lowercase-cue rules, all-caps rule (function rules_spans).
  2. LLM pass (redact_llm.py, run first, stored in data/clean/llm_names.jsonl): every exact occurrence, case-insensitive and
     word-bounded, of each LLM-detected name within the same record (thread titles also get their record's names).
  3. overlapping spans are merged and replaced with [name]; then public_ok is computed on the MASKED text: False when an
     honorific / role / "named" cue still sits next to an unmasked capitalised (or cue-lowercase) token, so the site can hide the record.
Run: LLM_RPM=300 .venv/bin/python 03_engine/redact_llm.py ; .venv/bin/python 03_engine/redact.py
(writes data/clean/engine_corpus_redacted.jsonl and prints counts only)"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collectors.common import CLEAN, read_jsonl, write_jsonl

MASK = "[name]"
KEEP = {w.lower() for w in """Urban Company UrbanClap UC InstaHelp Insta Help Native Snabbit Pronto Housejoy Sulekha Justdial NoBroker
Amazon Flipkart Google Swiggy Zomato Blinkit Zepto Paytm PhonePe Reddit YouTube Play Store App Apple iPhone Android Aquaguard Kent
LG Samsung Whirlpool Daikin Voltas Godrej Havells Bengaluru Bangalore Mumbai Delhi Gurgaon Gurugram Noida Pune Hyderabad Chennai
Kolkata Ahmedabad Jaipur Lucknow Chandigarh India Indian AC RO Diwali Holi Maid Cook Plumber Carpenter Electrician
Madam Didi Bhaiya Bhai Sir Hindi Kannada Tamil Telugu Marathi Bengali Ncr Hai Kar Nahi Nhi Bhi Kya Acha Accha Sirf Kuch Bas Yaar
Sunday Monday Tuesday Wednesday Thursday Friday Saturday
Bosch Panasonic Eureka Forbes Techsquad Porter Ola Uber Helpling RentoMojo MyGate Ikea Mounjaro Sony
Naye Nayi Main Mein Aur Par Yeh Woh Jab Tab Sab Ab Toh Abhi Aaj Kal Phir Jaise Waise Isliye Lekin Magar Agar Kyunki Bahut Bohot
Thoda Zyada Jyada Sahi Galat Kaam Paise Paisa Ghar Log Wala Wali Wale Kuchh Koi Kaun Kitna Kitne Kaise Kyon Kyu Hota Hoti Hote Hua
Hui Hue Raha Rahi Rahe Gaya Gayi Gaye Karo Karna Karta Karte Dena Lena Milega Chahiye Tha Thi The Hain Ho Se Ko Ne Ki Ka Ke Hi""".split()}
# general Hinglish function words: never a name when they follow a cue (lowercase rules only)
HINGLISH = {w.lower() for w in """hai hain ho hoga hogi tha thi the ka ki ke ko ne se me mein main aur par pe yeh ye woh wo kya kyun kyu nahi nhi bhi
toh to ab jab tab sab abhi aaj kal phir jaise waise isliye lekin magar agar kyunki bahut bohot thoda zyada jyada sahi galat kaam paise ghar log
wala wali wale koi kaun kitna kitne kaise hota hoti hote hua hui hue raha rahi rahe gaya gayi gaye karo karna karta karte dena lena milega chahiye
tumhara tumhari hamara hamari mera meri apna apni unka unki iska iski uska uski jo jis jise yahan wahan yaha vaha aisa aise waisa bilkul sirf bas
kuch kuchh sabse isme usme isse usse inko unko mujhe tumhe humein hume aapko aapke aapki aapka bhai bhaiya didi sir madam kaka kaki chacha chachi""".split()}
ROLE = r"(?:technician|partner|professional|pro|guy|person|plumber|electrician|carpenter|beautician|cleaner|maid|lady|boy|worker|staff|agent|executive|didi|bhaiya|bhai|uncle|aunty)"
RULES = [
    re.compile(rf"\b(?i:{ROLE}) (?i:named |called |name is |mr\.? |ms\.? )?([A-Z][a-z]{{2,}})(?: [A-Z][a-z]{{2,}})?"),
    re.compile(r"\b(?:Mr|Mrs|Ms|Miss|Dr|Shri|Smt)\.? ([A-Z][a-z]{2,})(?: [A-Z][a-z]{2,})?"),
    re.compile(r"\b([A-Z][a-z]{2,})(?= (?:ji|bhaiya|bhai|sir|madam|ma'am|didi)\b)"),
    # Title-case name in brackets right after a role word: "Technician (Name Surname)"
    re.compile(rf"\b(?i:{ROLE})\s*\(([A-Z][a-z]{{2,}}(?: [A-Z][a-z]{{2,}})?)(?=\))"),
    # Title-case or ALLCAPS name before a kinship/respect term
    re.compile(r"\b([A-Z][a-z]{2,})(?= (?i:kaka|kaki|chacha|chachi|mama|mami|bhabhi|anna|akka|uncle|aunty|auntie|ji)\b)"),
    # Title-case name attached to "ji" without a space: "Vijayji"
    re.compile(r"\b([A-Z][a-z]{3,})(?=ji\b)"),
    # companion / thanks cues: "came along with <Name>", "thanks to <Name>", "thank you <Name>"
    re.compile(r"\b(?i:along with|accompanied by|together with|thanks to|thank you|thanks) ([A-Z][a-z]{2,})(?: [A-Z][a-z]{2,})?"),
]
# lowercase names (reviews are often typed without capitals); each needs a cue AND an out-of-dictionary token
LOWER_RULES = [
    re.compile(r"\b(?i:named|name is|naam hai|called|along with|accompanied by|thanks to|thank you|thanks|with) ([a-z]{4,})\b"),
    re.compile(r"(?:^|[.!?\n]\s*)([a-z]{4,})(?= (?:did|was|came|said|told|called|asked|arrived|will|has|had|is|also|never|always)\b)"),
    re.compile(r"\b([a-z]{4,})(?= (?:ji|didi|bhaiya|bhai|aunty|uncle|madam|sir)\b)"),
    re.compile(r"\b(?:jo|wo|woh|ye|yeh) ([a-z]{4,})(?= (?:ki|ka|ke|ne|ko)\b)"),
]
ALLCAPS_RULE = re.compile(r"\b([A-Z]{3,})(?= (?i:kaka|kaki|chacha|chachi|mama|mami|bhabhi|bhaiya|didi|ji|sir|madam)\b)")


# lowercase entries of the system word list = common words; its capitalised entries (proper nouns) are not used
WORDS = {w for w in Path("/usr/share/dict/words").read_text().split() if w.islower()} if Path("/usr/share/dict/words").exists() else set()
NAMEISH = re.compile(r"^[A-Z][a-z]{2,}$")


def _keep(span):
    """True when the span is not a plausible personal name: a brand/city/role word, a common word, or not Title-case."""
    ws = span.split()
    return not ws or not all(NAMEISH.match(w) for w in ws) or all(w.lower() in KEEP or w.lower() in WORDS for w in ws)


def _lowname(w):
    """Lowercase token that could be a typed-in name: alphabetic, not an English word, brand or Hinglish function word."""
    if not w.isalpha() or len(w) < 4 or w in WORDS or w in KEEP or w in HINGLISH:
        return False
    # the word list has few inflections: also reject plural / past / -ing / -ly forms of a listed word
    return not any(w.endswith(suf) and (w[:-len(suf)] in WORDS or w[:-len(suf)] + "e" in WORDS)
                   for suf in ("s", "es", "ed", "d", "ing", "ly", "er", "ers", "ment", "ments", "ness"))


def rules_spans(text, doc):
    """Step 1: spans from spaCy PERSON entities and the cue rules."""
    spans = [(e.start_char, e.end_char) for e in doc.ents if e.label_ == "PERSON" and not _keep(e.text)]
    for rx in RULES:
        spans += [(m.start(1), m.end(0)) for m in rx.finditer(text) if not _keep(m.group(0)[m.start(1) - m.start(0):])]
    for rx in LOWER_RULES:
        spans += [(m.start(1), m.end(1)) for m in rx.finditer(text) if _lowname(m.group(1))]
    spans += [(m.start(1), m.end(1)) for m in ALLCAPS_RULE.finditer(text) if m.group(1).lower() not in KEEP | HINGLISH and m.group(1).lower() not in WORDS]
    return spans


TITLES = {"bhaiya", "bhaiyya", "bhai", "didi", "ji", "sir", "madam", "ma'am", "anna", "annae", "garu", "uncle", "aunty", "auntie", "akka",
          "kaka", "kaki", "chacha", "chachi", "mama", "mami", "bhabhi", "thambi", "annan"}


def llm_spans(text, names):
    """Step 2: every exact occurrence (case-insensitive, word-bounded) of each LLM-detected name."""
    spans = []
    for n in names:
        n = n.strip()
        if len(n) < 2 or n.lower() in TITLES or n.lower() in KEEP or n.lower() in HINGLISH:
            continue
        spans += [(m.start(), m.end()) for m in re.finditer(r"(?<!\w)" + re.escape(n) + r"(?!\w)", text, re.I)]
    return spans


def apply_mask(text, spans):
    """Step 3: merge overlapping spans and replace each merged span with the mask."""
    out, last, cur = [], 0, None
    merged = []
    for s, e in sorted(spans):
        if cur and s <= cur[1]:
            cur[1] = max(cur[1], e)
        else:
            cur = [s, e]
            merged.append(cur)
    for s, e in merged:
        out += [text[last:s], MASK]
        last = e
    return "".join(out + [text[last:]]), len(merged)


_T = "|".join(sorted(TITLES, key=len, reverse=True))
_ROLES = r"(?:technician|partner|professional|executive|agent|manager|plumber|electrician|carpenter|beautician|cleaner|maid|worker|staff|person|guy|lady|boy)"
_CAP = r"(?!\[name\])[A-Z][a-z]{2,}"
RISK = [re.compile(rf"\b(?i:{_ROLES})\s*[,:(-]?\s*(?i:named |called |name is |mr\.? |ms\.? )?({_CAP})"),
        re.compile(rf"\b({_CAP})\s+(?i:{_T})\b"),
        re.compile(rf"\b(?i:{_T})\s+({_CAP})"),
        re.compile(rf"\b(?i:named|name is|called|thanks to|thank you|along with|spoke to|talked to|from support)\s+({_CAP})"),
        re.compile(rf"\b(?:Mr|Mrs|Ms|Miss|Dr|Shri|Smt)\.?\s+({_CAP})"),
        re.compile(rf"\b({_CAP})\s+(?i:from (?:support|customer care|uc|urban company))\b")]


def public_ok(masked):
    """False when a name cue still sits next to an unmasked capitalised token that is not a brand/place/common word."""
    for rx in RISK:
        for m in rx.finditer(masked):
            w = m.group(1)
            if w.lower() not in KEEP and w.lower() not in HINGLISH and w.lower() not in WORDS:
                return False
    for m in re.finditer(r"\b(?i:named|name is|naam hai)\s+([a-z]{4,})\b", masked):
        if _lowname(m.group(1)):
            return False
    return True


def redact(text, doc, llm_names=(), use_rules=True):
    spans = (rules_spans(text, doc) if use_rules else []) + llm_spans(text, llm_names)
    return apply_mask(text, spans)


def main():
    import spacy
    from redact_llm import load_names
    nlp = spacy.load("en_core_web_sm", disable=["parser", "lemmatizer", "tagger", "attribute_ruler"])
    names = load_names()
    rows = read_jsonl(CLEAN / "engine_corpus.jsonl")
    n_masked = n_rec = n_ok = 0
    for r, doc in zip(rows, nlp.pipe((r["text"] for r in rows), batch_size=256)):
        ln = names.get(r["id"], [])
        r["text"], k = redact(r["text"], doc, ln)
        n_masked += k
        n_rec += k > 0
        ok = public_ok(r["text"])
        if r.get("thread_title"):
            t = r["thread_title"]
            r["thread_title"], _ = redact(t, nlp(t), ln + names.get("T:" + t, []))
            ok = ok and public_ok(r["thread_title"])
        r["public_ok"] = ok
        n_ok += ok
    write_jsonl(CLEAN / "engine_corpus_redacted.jsonl", rows)
    print(f"{len(rows)} records, {n_rec} with a masked name, {n_masked} spans masked, {n_ok} public_ok")


if __name__ == "__main__":
    main()
