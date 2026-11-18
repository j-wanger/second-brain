---
name: Count progress only by an evaluator the agents cannot edit
aliases: [velocity versus throughput, held-change share]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: score-final-state, type: overlaps, why: "shared: credit only what still holds later; differs: this one also requires that the agents cannot edit the evaluator that decides it"}
  - {to: guard-the-boundary-out-of-reach, type: borrows_from, why: "the evaluator sits where the agents cannot change it"}
status: dropped
demoted_to: count-only-held-work
---
When agents file the work, edit the checks and merge, merge counts overstate progress. Count a change only once an evaluator the agents cannot edit judges it correct, after a fixed audit window.

## Implementations
- notes/items/arxiv-org-abs-2610-36254.md: tuning an agent factory is multi-objective optimization under endogenous feedback, since agents affect the measures they are judged by (unmeasured framing)
- notes/items/arxiv-org-abs-2602-09185.md: AIDev reports merge rates from 57.4% (Cursor) to 88.0% (Claude Code); the note infers developers often merge their own agents' PRs, so merge rate is a weak quality label (inferred)
- sources/repos/aavetis__PRarena.md: public leaderboard ranks coding agents by merged over ready PRs, found by branch prefix or bot author; rates run 62.19% to 98.39%, with no check that merged work held (the case to avoid)
- sources/repos/mikolalysenko__instant-factory.md: an agent-factory README judges by cost per merged PR, agent usage plus CI minutes, beside failed fixes and follow-up work, labels estimates with their assumptions, and says PR count alone does not show improvement (unmeasured)

## History
- 2026-11-16 b65: created from the Instant Software Factories case study; no idea covers throughput counts when agents can edit their own evaluator
- 2026-11-17 b79: refined with the AIDev dataset paper; statement unchanged
- 2026-11-17 b110: refined with the PRarena repo study; statement unchanged
- 2026-11-18 b142: refined with the instant-factory repo; statement unchanged
- 2026-11-18 c: demoted to technique count-only-held-work on independent-verifier: 'Count a change only once an evaluator the agents cannot edit judges it correct' carries out 'Whoever judges whether work is right... should not be the one who made it' for progress metrics, adding an audit window.
