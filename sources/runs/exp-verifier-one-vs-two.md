---
type: run
id: exp-verifier-one-vs-two
preregistered: true
tests: [union-of-checkers-catches-more, rerun-one-checker-and-merge, independent-verifier]
feature: dual-verifier-merge
artifacts: [scripts/exp_verifiers.py, review/runs/exp-verifier-one-vs-two/]
status: planned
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
