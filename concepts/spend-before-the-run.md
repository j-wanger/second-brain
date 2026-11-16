---
name: Set a run's budget before launch, then let it run
aliases: [continue over restart, no kill-and-restart]
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: retry-only-on-the-cause, type: overlaps, why: "shared: a restart can cost more than the failure it answers; differs: this is about stopping a live run on a prediction, not retrying a failed one"}
  - {to: limits-outside-the-agent, type: bounds, why: "a hard cap still holds; this says not to cut runs early on a predicted failure inside that cap"}
---
Decide a run's budget or model before launch, from task signals, rather than stopping it midway on a predicted failure. A cold restart discards the exploration done and gets only the leftover budget.

## Implementations
- notes/items/arxiv-org-abs-2610-35971.md: plain continuation is compared with learned and matched-random kill-and-restart under a shared token cap; the authors point to state-preserving recovery (keeping edits and test output) as what works (unmeasured)
- notes/items/arxiv-org-abs-2610-35971.md: static task signals rank difficulty well, so per-task budget or model routing is set before launch (unmeasured; the supporting scaffold figure was lost in the note's extraction)

## History
- 2026-11-16 b10: created from the continue-or-restart paper; wasted-model-calls is the closest hub
