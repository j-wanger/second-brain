---
name: Feedback names what failed, not just a score
aliases: [diagnostic feedback, failing case plus reason]
kind: principle
state: proposed
hubs:
  - {hub: agent-self-correction, edge: used_for, part: "what the external check returns to the agent", conditions: null, evidence: "PAHF shopping judge names the one offending feature; post-action feedback carried most of the gain (27.0 to 66.9)", cost: "a checker that can localize the error"}
  - {hub: na-na, edge: applies_to, part: "tester-for-builder returns the failing case and its reason", conditions: null, evidence: "proposed", cost: null}
relations:
  - {to: self-correction-needs-external-signal, type: overlaps, why: "shared: an outside check drives the correction; differs: this is about what the check returns, not whether it exists"}
  - {to: verbal-reflection-on-failure, type: supports, why: "a named failure gives the reflection something concrete to diagnose"}
---
A check that drives correction should return the failing case and why it failed, not a pass rate. The agent can act on a named error; it cannot act on a number.

## Implementations
- notes/items/arxiv-org-abs-2602-16173.md: PAHF shopping uses a deterministic rule checker that names the single wrong attribute after each action

## History
- 2026-11-15 b2: created from PAHF, partial overlap with self-correction-needs-external-signal
