"""Plain-English notes for every field the tagger returns, plus its measured accuracy on the held-out test set.

TEST is copied from 03_engine/golden/test_scores.json (model gemini-3.5-flash-lite, prompt v3; scored once on 70
posts against the owner's hand labels). It is frozen: the test is not re-run, so these numbers do not drift.
verdict: pass = met the pre-registered bar (accuracy >= 0.80, beats always-guess-the-commonest-answer, precision and
recall >= 0.70, at least 10 real cases); fail = missed it; unvalidated = fewer than 10 real cases to judge.
Fields with no TEST entry were never scored and are shown as untested."""

TEST = {
    "relevance": {"accuracy": 0.771, "n": 70, "verdict": "fail", "majority": 0.343},
    "target_brand": {"accuracy": 0.8, "n": 70, "verdict": "pass", "majority": 0.5},
    "uc_use_shown": {"accuracy": 0.929, "n": 70, "verdict": "pass", "majority": 0.7},
    "topic": {"accuracy": 0.814, "n": 70, "verdict": "pass", "majority": 0.743},
    "post_type": {"accuracy": 0.757, "n": 70, "verdict": "fail", "majority": 0.229},
    "category": {"accuracy": 0.7, "n": 70, "verdict": "fail", "majority": 0.429},
    "city": {"accuracy": 1.0, "n": 52, "verdict": "pass", "majority": 0.423},
    "uc_tenure": {"accuracy": 0.762, "n": 21, "verdict": "unvalidated", "majority": 0.952},
    "booking_episodes": {"accuracy": 0.714, "n": 21, "verdict": "fail", "majority": 0.524},
    "rebook_status": {"accuracy": 0.619, "n": 21, "verdict": "unvalidated", "majority": 0.81},
    "no_rebook_reason": {"accuracy": 0.667, "n": 21, "verdict": "unvalidated", "majority": 0.905},
    "dissatisfaction_driver": {"accuracy": 0.524, "n": 21, "verdict": "fail", "majority": 0.333},
    "planned_vs_reactive": {"accuracy": 0.867, "n": 45, "verdict": "fail", "majority": 0.756},
    "need_trigger": {"accuracy": 0.8, "n": 45, "verdict": "fail", "majority": 0.778},
    "need_without_uc": {"accuracy": 0.857, "n": 70, "verdict": "fail", "majority": 0.814},
    "redo_warranty_refund": {"accuracy": 0.986, "n": 70, "verdict": "unvalidated", "majority": 0.929},
    "same_pro_preference": {"accuracy": 0.986, "n": 70, "verdict": "unvalidated", "majority": 0.971},
}

# field -> (short label, what it means in plain words)
NOTES = {
    "relevance": ("What kind of post", "Sorts the post: a UC customer describing their own booking, someone with a home-service need who did not use UC, feedback on the UC app, or not relevant."),
    "target_brand": ("Which brand it is about", "Whether the post is about Urban Company, a competitor, several brands, or no brand."),
    "uc_use_shown": ("Writer used UC", "True only when the writer describes their own UC booking, visit or support contact."),
    "topic": ("Topic", "Home service, a product bought, the writer's own maid or cook, service partners or investors, or something else."),
    "city": ("City", "The city the writer lives or works in, if the post says so."),
    "post_type": ("Kind of post", "Complaint, praise, mixed, suggestion, question, or advice to others."),
    "category": ("Service category", "Beauty, cleaning, AC and appliances, electrician or plumber, painting, InstaHelp."),
    "uc_tenure": ("UC history", "First booking, repeat user, or former user, when stated."),
    "booking_episodes": ("Bookings described", "How many UC bookings the post describes: none, one, or two or more."),
    "gap_between_bookings": ("Time between bookings", "Stated gap between two bookings: days, weeks, months or years."),
    "need_trigger": ("What prompted the need", "A breakdown, a routine falling due, guests, a move, a pest problem, and so on."),
    "planned_vs_reactive": ("Planned or reactive", "Planned (scheduled or routine) or reactive (something broke)."),
    "first_option_stated": ("First option tried", "Who the writer turned to first, only when the post says so."),
    "next_will_use": ("Will use next time", "Who the writer says they will use next time."),
    "recommends": ("Recommends", "Who the writer recommends to others."),
    "off_app_alternatives": ("Alternatives to UC", "Options used or seriously considered instead of UC: local pro, society vendor, a contact, DIY, other app."),
    "rebook_status": ("Will they book UC again", "Rebooked, intends to, at risk, or lost. Unknown when the post does not say."),
    "lost_basis": ("Why counted as lost", "Lost by action (stopped, deleted the app) or by stated intent."),
    "rebook_reason": ("Reasons to come back", "Stated reasons for using UC again: quality, convenience, trust, value, same professional."),
    "no_rebook_reason": ("Reasons not to come back", "Stated reasons for not using UC again: price, quality or damage, no-show, cheaper local option, support."),
    "dissatisfaction_driver": ("What went wrong", "Price, quality, damage or safety, delay or no-show, support or refund, app or billing."),
    "same_pro_preference": ("Wants the same professional", "The writer asks for or values getting the same professional again."),
    "need_without_uc": ("Need met without UC", "The post names a concrete home-service need with no UC use shown."),
    "redo_warranty_refund": ("About a redo or refund", "The post is about a redo, a warranty claim or a refund."),
    "household_type": ("Household", "Family with kids, couple, single or flatmates, elderly parents, joint family."),
    "acquisition_channel": ("How they found UC", "Referral, ads, app-store search, society or offline, switched from another app."),
}

VALUE_LABELS = {
    "uc_customer_experience": "UC customer, own experience", "service_need_or_choice": "Home-service need, no UC use shown",
    "uc_app_feedback": "Feedback on the UC app", "uc_product_experience": "UC product bought (not a service)",
    "provider_or_investor": "About service partners or investors", "not_relevant": "Not relevant",
    "uc": "Urban Company", "competitor": "A competitor", "multiple": "Several brands", "none": "None",
    "home_service": "Home service", "product_purchase": "Product bought", "domestic_employment": "Own maid or cook",
    "other": "Other", "unknown": "Not stated", "unclear": "Not shown",
}


def notes(tags):
    """field_notes for one tag result: label, plain meaning, and test accuracy for every returned field."""
    out = {}
    for f, v in tags.items():
        if f in ("evidence", "quote"):
            continue
        label, plain = NOTES.get(f, (f.replace("_", " ").capitalize(), ""))
        t = TEST.get(f)
        trusted = bool(t and t["verdict"] == "pass")
        out[f] = {"label": label, "plain": plain, "trusted": trusted,
                  "test": t or {"verdict": "untested"},
                  "value_label": VALUE_LABELS.get(v) if isinstance(v, str) else None}
    return out
