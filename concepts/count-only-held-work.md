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
---
When agents file the work, edit the checks and merge, merge counts overstate progress. Count a change only once an evaluator the agents cannot edit judges it correct, after a fixed audit window.

## Implementations
- notes/items/arxiv-org-abs-2610-36254.md: tuning an agent factory is multi-objective optimization under endogenous feedback, since agents affect the measures they are judged by (unmeasured framing)
- notes/items/arxiv-org-abs-2602-09185.md: AIDev reports merge rates from 57.4% (Cursor) to 88.0% (Claude Code); the note infers developers often merge their own agents' PRs, so merge rate is a weak quality label (inferred)

## History
- 2026-11-16 b65: created from the Instant Software Factories case study; no idea covers throughput counts when agents can edit their own evaluator
- 2026-11-17 b79: refined with the AIDev dataset paper; statement unchanged
