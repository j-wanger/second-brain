---
name: Date every benchmark item and keep cumulative named releases
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
  - {to: plan-benchmark-retirement, as: technique}
---
Give every item a release date and freeze the set as cumulative named releases; score each model on items dated after its training cutoff beside the full set, and compare results only within one release.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench's contest_date per problem, release_v1 (400 problems) to release_v6 (1055), date-window filter applied after the run in compute_scores.py
- sources/repos/LiveCodeBench__LiveCodeBench.md: second study of the repo: --start_date and --end_date recompute scores over a contest-date window; the paper reports DeepSeek models only after August 2023
- sources/repos/da-123-snake__Mutantion-Generation-Study.md: the bundled post-LLM fault set offers subsets by time window, since older benchmarks may sit in training data (unmeasured)

## History
- 2026-11-17 b77: created from LiveCodeBench
- 2026-11-17 b98: Sources line from a second LiveCodeBench repo study
- 2026-11-17 b121: Sources line from the mutant-generation study repo
- 2026-11-18 b139: Sources line from the SWT-Bench repo study
- 2026-11-18 f-b139: verifier b139 (log 19064): SWT-Bench Sources line removed; a one-off subset balanced across a cutoff has no dated releases, now an Implementations line on benchmark-contamination
- 2026-11-19 b168: attached to plan-benchmark-retirement as technique (promotion pass): how a set is refreshed while results stay comparable; also a contamination control
