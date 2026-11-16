---
name: Feedback names what failed, not just a score
aliases: [diagnostic feedback, failing case plus reason]
kind: principle
parent: self-correction-needs-external-signal
hubs:
  - {hub: agent-self-correction, edge: used_for, part: "what the external check returns to the agent", conditions: null, evidence: "PAHF shopping judge names the one offending feature; post-action feedback carried most of the gain (27.0 to 66.9)", cost: "a checker that can localize the error"}
relations:
  - {to: verbal-reflection-on-failure, type: supports, why: "a named failure gives the reflection something concrete to diagnose"}
---
The outside check should return the failing case and why it failed, not a pass rate. The agent can act on a named error; it cannot act on a number.

## Implementations
- notes/items/arxiv-org-abs-2602-16173.md: PAHF shopping uses a deterministic rule checker that names the single wrong attribute after each action
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce returns the failed rule at delivery for a capped repair; repair alone gave 2.1-5.2 points

## History
- 2026-11-15 b2: created from PAHF, partial overlap with self-correction-needs-external-signal
- 2026-11-15 s1: overlaps turned into parent (it specifies the content of the external signal); project content moved to consumption layer
- 2026-11-15 b3: refined with TellOnce; statement unchanged
