---
name: Check behaviour that unfolds over an interaction on the trace, not a snapshot
aliases: [temporal property monitor, interaction-level checks]
kind: principle
parent: run-the-change-to-verify
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: evaluate-memory-over-time, type: overlaps, why: "shared: one snapshot hides failures that only show across time; differs: that one scores memory as facts change, this one checks any behaviour across successive states of a run"}
---
Applied to behaviour that unfolds across an interaction, such as where focus goes after a dialog opens: a check of one snapshot cannot see it. State each property over successive states and check it on the recorded run.

## Implementations
- notes/items/arxiv-org-abs-2609-17959.md: an explorer drives keyboard actions, a state extractor records each settled state, and a monitor checks temporal-logic properties such as focus moving inside an opened dialog, with no model in the loop

## History
- 2026-11-17 b73: created from the accessibility temporal-monitor paper as a child of run-the-change-to-verify (adds: properties over successive states, not one snapshot)
- 2026-11-17 b81: per-turn-tool-call-rules (technique) attached from Alibaba's skill-up; statement unchanged
