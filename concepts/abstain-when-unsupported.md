---
name: Say it is missing instead of inventing it
aliases: [abstention, premise awareness]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "questions whose answer was never stored", conditions: null, evidence: "LongMemEval abstention category (30 false-premise questions)", cost: null}
  - {hub: na-na, edge: applies_to, part: "test designer flags interface claims the intent does not support; plant one in the anchor set", conditions: null, evidence: "proposed", cost: null}
relations:
  - {to: ask-before-acting-when-ambiguous, type: overlaps, why: "shared: notice missing information instead of guessing; differs: that one asks for it, this one reports it missing"}
---
When the needed information was never given or a premise is false, the agent should say so rather than fill the gap with invented behaviour.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval scores abstention on false-premise questions as a separate ability

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: relation added to ask-before-acting-when-ambiguous (partial overlap)
