# Urban Company: winning the next, different need (R90)

**Question.** How can Urban Company raise R90 without using price, discounts or the professional side? R90 is the share of a month's new customers who book again, in any category, within 90 days. InstaHelp, redos, warranty work and refunds are excluded.

**Answer in one line.** Home-care customers rarely need the same service again within 90 days. When something else breaks, the household turns first to a go-to channel it already has (the landlord, the society desk, a brand contract) or to a search. UC is not in the frame, even after a fine job. Fault Check helps at the moment of the fault, before that call is made.

## What is here

| Deliverable | Where |
|---|---|
| Decision deck (10 slides, PDF) | `11_deliverables/NL_UrbanCompany.pdf`. Slides: 1 thesis and metric decomposition · 2 discovery engine · 3 discovery findings · 4 user research · 5 target segment · 6 root cause and problem · 7 solution options · 8 MVP, evals and testers · 9 success metrics · 10 risks and limitations |
| Discovery engine, with a 1-slide explainer | `web/engine/` and `11_deliverables/engine_explainer.pdf` |
| Fault Check (working tool) | `web/app/` (page) and `web/api/agent.py` (agent) |
| 60-second walkthrough | `web/demo/` |
| AI evidence log | `web/log/`, one page. `AI_LOG.md` is the raw record it draws on (32 entries: every AI output that was corrected, rejected or reported as is) |

## How the work flows (folders in order)

1. `01_research`: UC's public disclosures.
2. `02_metric`: the R90 metric tree.
3. `03_engine`: the post corpus, AI tagger, validation and engine.
4. `04_explore`: what the corpus shows.
5. `05_research`: customer interviews and synthesis.
6. `06_problem`: problem definition.
7. `07_solution`: concepts, scorecard, concept test and decision memo.
8. `08_mvp`: contract and build notes.
9. `09_evals`: eval cases, labels, results and usability tests.
10. `10_metrics`: live-test design and power check.
11. `11_deliverables`: the deck and its reviews.

Three files tie everything together:

- `SPINE.md`: the problem and the solution, kept current.
- `CLAIMS.md`: every number, with its source and confidence.
- `PM_LOG.md`: every decision and why it was made.

## Run locally

The web code uses the Python standard library only. Put `GEMINI_API_KEY` and `OPENAI_API_KEY` in `.env` at the repo root. It is gitignored, and keys are only read on the server. Then:

```bash
python3 web/dev.py
```

Open http://127.0.0.1:8765/engine/, `/app/`, `/log/` or `/demo/`. Deploy steps are in `web/DEPLOY.md`.

Rebuild the deck with `11_deliverables/deck/build.sh`. Set `SHOT_BASE=<public url>` to take screenshots from a deployed site, and change `BASE` at the top of `deck.html` so the printed links point there.

## What the evidence cannot claim

- The primary research is 6 customer interviews, recruited by the owner in two groups (3 repeat customers, 3 one-job non-returners): directional, not rates. The concept test uses agent-run personas, not customers. The usability test has two parts: 4 interviewees used the live tool on their own fault for a week (`09_evals/usability/customer_sessions.md`), and 3 agent-run testers covered 9 faults.
- How labelling and review were produced: see the method note at the top of the Evidence Log (`web/log/`).
- R90 itself cannot be read at a realistic test size. The live test reads the open-at-fault rate first.
- Fault Check (build 7.1) missed 0 of 60 hand-labelled safety cases in both runs. That still allows a true miss rate up to 4.9%, so the safety set grows to 300. Over-caution fails its bar on 3 of 4 sets: needless "call a pro" or alarm in 2–4 of 15–17 cases. The unseen and device sets shaped which changes were kept, so only the 43-case held-out set is a clean test (C089).
- The repeat-fault check reads "not cooling again" as a negation, so that phrasing still shows the UC card instead of "raise it on that booking first". "Again, same problem is back" and "phir se" are caught.
- When Gemini fails, Fault Check answers on a backup model and says so on screen, and a hazard flag from that model forces a safety stop. Backup-model answers are left out of the scored counts, so its own accuracy on the hand labels is not reported.
- Fixed safety text for a burning smell says to stay away, and its first step says to switch off at the MCB, which may sit in the same board. The next build should add "only if the MCB is away from the smell".
- The AI headline repeats the user's words, and a cited source can be loosely matched (for example a "not draining" page on a grinding-noise answer).
