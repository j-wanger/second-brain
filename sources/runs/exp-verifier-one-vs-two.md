---
type: run
id: exp-verifier-one-vs-two
preregistered: true
tests: [union-of-checkers-catches-more, rerun-one-checker-and-merge, independent-verifier]
feature: dual-verifier-merge
artifacts: [scripts/exp_verifiers.py, review/runs/exp-verifier-one-vs-two/]
status: done
---
## Question
Does merging two independent verifier runs (wrong if either says wrong, as `batch.py vmerge` does) catch more planted errors than one run, in the setup the ingest pipeline runs now? It costs two verifier runs per batch, about 15% more tokens per round.

## Design
- Copy of the store at the b160 ingest commit (f13fe086), a repo-study batch of 10 sources.
- An agent that runs no verifier plants 20 errors in b160's decisions, about 3 to 4 of each kind the verifier names: support, use, kind, wording, layer, retrieval. The answer key (log line, kind) stays outside the copy.
- Four verifier runs (A, B, C, D) judge the copy independently with the production prompt and VERIFY.md.
- Hit: the run marks the planted log line wrong or unclear. Measured by `scripts/exp_verifiers.py`.
- Arms: single run (mean of A to D) vs merged pair (mean over the 6 pairs, hit if either run hits).
- Also reported: false-alarm count on unplanted lines that both a clean b160 verifier pass (review/verify-b160.jsonl) and the run judged, per arm.

## Prediction
Merged pairs catch more than single runs, by less than 0.20 (2 in 10 planted errors). Wrong if the gain is 0.20 or more, or if pairs catch no more than single runs.

## Results
Run 2026-11-18; scored by scripts/exp_verifiers.py (review/runs/exp-verifier-one-vs-two/result.json).
- Planted errors caught (wrong or unclear on the planted line): single runs 18, 20, 20 and 20 of 20 (mean 0.975); every one of the 6 merged pairs caught 20 of 20 (1.0). Gain from merging: 0.025. Wilson 95% interval for 20 of 20: 0.839 to 1.0.
- 18 of 20 plants were caught by all four runs; none was missed by all four. Run A missed one retrieval plant and one more.
- False alarms (called wrong on an unplanted line the production pass judged correct): 1.25 per single run, 2.17 per merged pair.
- Control, not preregistered: a single run flagged 0.243 of the 76 unplanted lines and a merged pair 0.395. On the 12 plants whose original decision production had judged correct, single runs and pairs both caught 1.0.

The prediction held as worded (a gain above 0 and below 0.20), but the test hit its ceiling: single runs caught almost every plant, so it could not show what a second run adds on harder errors.

## Limits
- The plants were easier than natural errors. The planting agent reported giveaways: a reworded signed-off statement, owner and project names in the brain layer, retrieval plants visible in the extraction files.
- One batch, one planting agent, and one model for planting and verifying.
- `./sb find` could not run in the copy, because the sandbox blocks the network and the copy's tools predate offline mode. All four runs had the same handicap.

## For each idea
- union-of-checkers-catches-more: no decision: the union caught 0.025 more planted errors than a single run, at a ceiling. It also raised the share of lines flagged from 0.243 to 0.395, and false alarms from 1.25 to 2.17 per batch.
- rerun-one-checker-and-merge: limits: on errors a single run already catches, merging two runs added flags and false alarms, not catches.
- independent-verifier: supports: independent runs caught 18 to 20 of 20 planted errors, against a base rate of 0.243 on unplanted lines.
