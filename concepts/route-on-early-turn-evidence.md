---
name: Judge difficulty from a cheap model's first turns, not the task text
aliases: [early-turn routing, cascade with value head, explore-then-route]
kind: pattern
parent: match-compute-to-difficulty
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: spend-before-the-run, type: overlaps, why: "shared: decide on a run's own early evidence; differs: that one keeps a live run going, this one hands a stuck task to a stronger model"}
status: dropped
demoted_to: route-on-early-turn-evidence
---
Applied to choosing a cheap or strong model: the task text may not show how hard a task is; the cheap model's first turns (files found, failing tests) can. Whether a learned router on them transfers across repositories is unsettled.

## Implementations
- notes/items/arxiv-org-abs-2607-00053.md: SWE-Router runs the weak model K turns, then a value head on the partial trajectory decides continue or escalate
- notes/items/arxiv-org-abs-2607-00053.md: its more-information-never-hurts theorem holds for the ideal Bayes rule, not for a learned head, so it adds no practical guarantee
- notes/items/arxiv-org-abs-2607-00053.md: deterministic first-turn signals (module found, failed test runs, files touched) could stand in for a learned head (inferred, unmeasured)

## History
- 2026-11-17 b75: created from SWE-Router; match-compute-to-difficulty says to estimate difficulty but not from what, and this adds the mechanism
- 2026-11-17 b81: refined with the Agent-as-a-Router paper; router-gained-from-past-pass-rates (evidence+) and single-strong-model-beat-router (evidence-) attached; statement unchanged, since it already leaves router transfer unsettled
- 2026-11-17 f-b75: most-agent-failures-sudden attached as evidence- (verifier b75, log 11554); statement unchanged, as it already calls transfer unsettled
- 2026-11-17 f-b81: Agent-as-a-Router line moved to match-compute-to-difficulty (verifier b81, log 12301): prior pass rates are known before any turn runs; router-gained-from-past-pass-rates and single-strong-model-beat-router also moved there (logs 12302, 12305); statement unchanged
- 2026-11-18 c: demoted to technique route-on-early-turn-evidence on match-compute-to-difficulty: "Applied to choosing a cheap or strong model ... the cheap model's first turns ... can" show difficulty is a specific way to carry out match-compute-to-difficulty's "estimate difficulty and choose per task".
