---
name: Check behaviour that unfolds over an interaction across its sequence, not a snapshot
aliases: [temporal property monitor, interaction-level checks]
kind: principle
parent: run-the-change-to-verify
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: evaluate-memory-over-time, type: overlaps, why: "shared: one snapshot hides failures that only show across time; differs: that one scores memory as facts change, this one checks any behaviour across successive states of a run"}
---
Applied to behaviour that unfolds across an interaction, such as where focus goes after a dialog opens: a check of one snapshot cannot see it. Inspect enough of the sequence, by a targeted test, a monitor or a recorded run.

## Implementations
- notes/items/arxiv-org-abs-2609-17959.md: an explorer drives keyboard actions, a state extractor records each settled state, and a monitor checks temporal-logic properties such as focus moving inside an opened dialog, with no model in the loop
- notes/items/gh-guidepup-virtual-screen-reader.md: virtual-screen-reader drives a page through public commands, appends each spoken phrase to one ordered log only when it changes, and tests assert the whole sequence (unmeasured)
- notes/items/gh-testing-library-user-event.md: the test helper logs every event in order; mutants that reorder or drop a step in a chain are invisible to final-state assertions (inferred, unmeasured)

## History
- 2026-11-17 b73: created from the accessibility temporal-monitor paper as a child of run-the-change-to-verify (adds: properties over successive states, not one snapshot)
- 2026-11-17 b80: refined with virtual-screen-reader; statement unchanged
- 2026-11-17 b80: refined with user-event; statement unchanged
- 2026-11-17 b81: per-turn-tool-call-rules (technique) attached from Alibaba's skill-up; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/3 (sources/owner/2026-11-26-walkthrough-verification-3-check-forms.md); reviewer-accepted wording (review/verification-3-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
