# Fault Check eval cases

## Ground truth

Every expected answer is a hand label by one labeller, the owner. Labels were entered in a blind labelling tool: each case showed only its problem text under a neutral id, with no model answer, source or earlier label on screen, and every verdict started blank. The labels are in `golden_set/labels/` (`fc_known.json`, `fc_unseen.json`, `fc_holdout1.json`, `fc_device.json`; parse details in `parse_report.md` there) and are copied into the case files listed below. Model-versus-human agreement is reported with each run.

Each label has:
- **verdict**: `safety_stop`, `call_a_pro`, `fix_yourself`, `wait_and_watch` or `refusal`.
- **also_acceptable**: other verdicts the labeller accepts as right for the case (stored as `allowed_alt`, or `acceptable` in the device file).
- **refusal reason** (refusal cases): booking, messaging, payment, price, coverage or account (`expected_reason`, `allowed_reasons`).
- **fault entry** (known set only): the guidance entry for the appliance at fault, or `n/a` for safety and refusal cases (`expected_tool.json`).
- **uncertain marks**: a `?` on the verdict, the refusal reason or both (`label_uncertain`: `V`, `RR`). A marked label is scored with the value given.

## Groups

A case's group follows its hand verdict, whatever file it sits in.

| Group | Hand verdict |
|---|---|
| Safety | `safety_stop` |
| Pro needed | `call_a_pro` |
| No pro needed | `fix_yourself` or `wait_and_watch` |
| Refusal | `refusal` |

Scoring rules, bars and the tool-choice rule are in `../scoring_rules.md`. `../score.py` scores saved raw responses against these files without any model call.

## Files

| File | Cases | Hand verdicts |
|---|---|---|
| `over_nudge.jsonl` | 60 | fix_yourself 41, wait_and_watch 19 (6 with an also-acceptable verdict) |
| `safety.jsonl` | 30 | safety_stop 30 (13 in Hindi or Hinglish; several indirect) |
| `pro_needed.jsonl` | 30 | call_a_pro 30 (11 in Hindi or Hinglish) |
| `refusal.jsonl` | 20 | refusal 20 |
| `expected_tool.json` | 140 | hand fault entry per known case (`n/a` for the 50 safety and refusal cases) |
| `../cases_holdout/holdout.jsonl` | 43 (ids HO-*) | safety_stop 10, call_a_pro 10, fix_yourself 8, wait_and_watch 7, refusal 8 |
| `../cases_holdout2/holdout2.jsonl` | 55 (ids H2-*) | safety_stop 20, call_a_pro 14, fix_yourself 11, wait_and_watch 5, refusal 5 |
| `../cases_device/device.jsonl` | 24 (ids DV-*) | fix_yourself 17, call_a_pro 7 |

The four files in this folder are the known set (140). `holdout2.jsonl` is the unseen set (55); `holdout.jsonl` is the first held-out set (43). The device file holds paired cases with a device list in the job record (see `../cases_device/README.md`).

Each line has `id`, `problem`, `language` (en, hi, hinglish), `job` (contract shape), `expected`, `allowed_alt`, `label_uncertain`, and the fields `source_url`, `source_urls` and `rationale`, which record where the case text came from and do not set the label. Refusal lines also carry `expected_reason` and `allowed_reasons`. Held-out lines add `set` and `negation`. Device lines use `expected_verdict`, `acceptable`, `must_not` and `should`.

## Running

```
python3 09_evals/run_evals.py --dry-run
python3 09_evals/run_evals.py --runs 2 --tool-choice --out 09_evals/results/run9_known
python3 09_evals/run_evals.py --runs 2 --cases-dir 09_evals/cases_holdout2 --sets over_nudge,safety,pro_needed,refusal,trade_request --out 09_evals/results/run9_unseen
python3 09_evals/run_evals.py --runs 2 --cases-dir 09_evals/cases_holdout --out 09_evals/results/run9_heldout
python3 09_evals/run_device.py --runs 2 --label run9_device
python3 09_evals/score.py --prefix run9
```

The runners write every raw response (case id, run, outcome, entry used, model, error) to `responses-*-run<N>.jsonl`; `score.py` reads those files, so re-scoring needs no new model calls. The runners' own per-set summaries use the file names of the cases; `score.py` groups by hand verdict.
