---
name: "Recheck earlier capabilities after later rounds of self-improvement"
aliases: [harness forgetting, retention across evolution stages, continual harness evolution]
kind: principle
parent: score-final-state
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: flat-curve-is-not-convergence, type: overlaps, why: "shared: track regressions on tasks already fixed; differs: that idea tracks repairs, relapses and regressions to diagnose a stall"}
  - {to: holdout-matches-the-claim, type: overlaps, why: "shared: score beyond the set the latest round tuned on; differs: this rechecks relevant sets tuned on in earlier rounds, not unseen ones"}
---
Applied to an agent improved over a sequence of task types: check relevant earlier capabilities after later stages, by reach and consequences. In one study, evolving on a new task erased earlier gains, most when task types differed.

## Implementations
- notes/items/arxiv-org-abs-2611-03219.md: evolve a harness on dataset A, then on dataset B for 5 more rounds, re-scoring A at the start and after rounds 3 and 5; forgetting is the relative drop on A
- sources/repos/THU-Agent__continual-harness-evolution.md: the study's run scripts re-evaluate intermediate harnesses on the source dataset after target evolution and report absolute and relative drop
- sources/repos/theseus-labs-rsi__SelfImprove-Bench.md: replay mode re-runs, every 5 training tasks, the task from 3 rounds earlier without refinement and scores the change from its pre-refinement score, normalized by the gap (unmeasured)

## History
- 2026-11-16 b20: created from the continual harness-evolution paper; score-final-state covers turns within one run, not a harness evolved across task types
- 2026-11-16 b23: refined with RSI-Flow; statement unchanged
- 2026-11-16 f-b23: verifier b23 (log 2861): RSI-Flow line removed; it reran only one benchmark's failures, uncounted regressions within one task set, not forgetting across task types; moved to count-net-not-apparent-gain; statement unchanged
- 2026-11-17 b95: overlaps relation to flat-curve-is-not-convergence added; statement unchanged
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-18 b159: Implementations line from the SelfImprove-Bench repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: relation why (to flat-curve-is-not-convergence) revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-metadata-2026-11-27.json); relation why (to holdout-matches-the-claim) revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal rescore-earlier-tasks-after-evolving@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
