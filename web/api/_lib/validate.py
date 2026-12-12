"""Copied verbatim from 03_engine/tagging/validate.py (keep in sync). Validation layer for tagger output (codebook v1). Enforces allowed values and the evidence gate: a non-default
value survives only if its evidence span is found in the TARGET text (after normalising case, quotes, whitespace).
Derives `relevance`. Returns (clean_tags, issues)."""
import re, unicodedata

CHOICE = ["uc", "local_pro", "society_vendor", "referral_contact", "domestic_help", "diy", "other_app"]
ENUM = {
    "target_brand": ["uc", "competitor", "multiple", "none"],
    "uc_use_shown": [True, False, "unclear"],
    "topic": ["home_service", "product_purchase", "domestic_employment", "provider_or_investor", "other"],
    "post_type": ["complaint", "praise", "mixed", "suggestion_or_feedback", "decision_or_question", "advice_to_others", "other"],
    "category": ["beauty_wellness", "cleaning_pest", "ac_appliance", "electric_plumb_carp", "painting_other", "instahelp", "multiple", "unknown"],
    "city_basis": ["text", "subreddit", "none"],
    "uc_tenure": ["first_time", "repeat_user", "former_user", "unknown"],
    "booking_episodes": ["one", "two_or_more", "none"],
    "gap_between_bookings": ["days", "weeks", "months", "years", "unknown"],
    "need_trigger": ["cycle_due", "breakdown_or_fault", "occasion_or_guests", "move_or_new_home", "seasonal", "pest_or_hygiene_event", "self_care_routine", "unknown"],
    "planned_vs_reactive": ["planned", "reactive", "unknown"],
    "first_option_stated": CHOICE + ["unknown"],
    "next_will_use": CHOICE + ["undecided", "unknown"],
    "rebook_status": ["rebooked", "intends_to", "at_risk", "lost", "unknown"],
    "lost_basis": ["action", "intent", "none"],
    "same_pro_preference": [True, False],
    "need_without_uc": [True, False],
    "redo_warranty_refund": [True, False],
    "household_type": ["family_with_kids", "couple", "single_or_flatmates", "elderly_in_home", "joint_family", "unknown"],
    "acquisition_channel": ["referral", "ad_or_social", "search_or_app_store", "offline_or_society", "switched_from_other_app", "unknown"],
}
LISTS = {
    "recommends": CHOICE,
    "off_app_alternatives": CHOICE[1:],
    "rebook_reason": ["pro_quality", "convenience", "trust_safety", "value", "same_pro_available", "other"],
    "no_rebook_reason": ["price_or_fees", "pro_quality_or_damage", "cancellation_or_no_show", "cheaper_local", "pro_went_off_platform", "policy_or_support", "need_not_recurred", "other"],
    "dissatisfaction_driver": ["price_or_fees", "quality", "damage_or_safety", "delay_or_no_show", "support_or_refund", "app_or_billing", "other"],
}
DEFAULT = {**{k: v[-1] if "unknown" in v or "none" in v else False for k, v in ENUM.items()},
           "target_brand": "none", "uc_use_shown": "unclear", "topic": "other", "post_type": "other",
           "booking_episodes": "none", "lost_basis": "none", "city_basis": "none"}
# Fields that need a TARGET span when set to a non-default value. Classification-style fields (brand, topic,
# post_type, category, city) and derived bookkeeping (lost_basis, city_basis) are judged on the whole text.
GATED = {"uc_use_shown", "uc_tenure", "booking_episodes", "gap_between_bookings", "need_trigger", "planned_vs_reactive",
         "first_option_stated", "next_will_use", "rebook_status", "same_pro_preference", "need_without_uc",
         "redo_warranty_refund", "household_type", "acquisition_channel"} | set(LISTS)


def norm(s):
    s = unicodedata.normalize("NFKC", str(s)).lower()
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\[name\]|<phone>|\[phone\]|<user>|<url>|<email>", " ", s)
    return re.sub(r"[^\w']+", " ", s).strip()


def span_ok(span, target):
    n = norm(span)
    return bool(n) and len(n.split()) <= 14 and n in norm(target)


def flatten(raw):
    """prompt v2 returns gated fields as {"value", "evidence"} pairs; turn them into the v1 shape (value + evidence map)."""
    if not isinstance(raw, dict):
        return raw
    out, ev = {}, dict(raw.get("evidence") or {}) if isinstance(raw.get("evidence"), dict) else {}
    for k, v in raw.items():
        if isinstance(v, dict) and "value" in v and k != "evidence":
            out[k] = v["value"]
            if v.get("evidence"):
                ev[k] = v["evidence"]
        else:
            out[k] = v
    out["evidence"] = ev
    return out


def validate(raw, target, source):
    raw = flatten(raw)
    t, issues = {}, []
    ev = raw.get("evidence") if isinstance(raw.get("evidence"), dict) else {}
    for k, allowed in ENUM.items():
        v = raw.get(k, DEFAULT[k])
        if isinstance(v, str) and v.lower() in ("true", "false") and True in allowed:
            v = v.lower() == "true"
        if v not in allowed:
            issues.append(f"{k}: invalid value {v!r}")
            v = DEFAULT[k]
        t[k] = v
    for k, allowed in LISTS.items():
        v = raw.get(k) or []
        v = v if isinstance(v, list) else [v]
        bad = [x for x in v if x not in allowed]
        if bad:
            issues.append(f"{k}: dropped invalid {bad}")
        t[k] = sorted({x for x in v if x in allowed})
    city = raw.get("city") or "unknown"
    t["city"] = city if isinstance(city, str) else "unknown"
    if t["city_basis"] == "subreddit" and source != "reddit":
        issues.append("city: subreddit basis on non-reddit record"); t["city"], t["city_basis"] = "unknown", "none"
    if t["city"] == "unknown":
        t["city_basis"] = "none"
    for k in GATED:
        v = t[k]
        if v == DEFAULT.get(k) or v == [] or v is False or v == "unclear":
            continue                      # only positive claims need a span; "no" / "unclear" are the safe side
        if not span_ok(ev.get(k, ""), target):
            issues.append(f"{k}: evidence missing or not in TARGET -> unset")
            t[k] = [] if k in LISTS else DEFAULT[k]
    if t["no_rebook_reason"] and t["rebook_status"] not in ("lost", "at_risk") and "no_rebook_reason" not in ev:
        issues.append("no_rebook_reason: without lost/at_risk status or own evidence -> unset"); t["no_rebook_reason"] = []
    if t["rebook_status"] != "lost":
        t["lost_basis"] = "none"
    t["relevance"] = derive_relevance(t, source)
    t["quote"] = (raw.get("quote") or "").strip()
    t["evidence"] = {k: ev[k] for k in ev if k in t and t[k] not in (DEFAULT.get(k), [], None)}
    return t, issues


def derive_relevance(t, source=None):
    if t["uc_use_shown"] is True and t["topic"] == "product_purchase":
        return "uc_product_experience"
    if t["uc_use_shown"] is True and t["target_brand"] in ("uc", "multiple") and t["topic"] == "home_service":
        return "uc_customer_experience"
    if t["topic"] == "home_service" and source in ("play", "appstore"):   # codebook v1.1: app reviewers are not needs UC could win
        return "uc_app_feedback"
    if t["topic"] == "home_service":
        return "service_need_or_choice"
    if t["topic"] == "provider_or_investor":
        return "provider_or_investor"
    return "not_relevant"
