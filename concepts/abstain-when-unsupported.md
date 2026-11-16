---
name: Say it is missing instead of inventing it
aliases: [abstention, premise awareness]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "questions whose answer was never stored", conditions: null, evidence: "LongMemEval abstention category (30 false-premise questions)", cost: null}
relations: []
---
When the needed information was never given or a premise is false, the agent should say so rather than fill the gap with invented behaviour.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval scores abstention on false-premise questions as a separate ability
- child: ask-before-acting-when-ambiguous (say so as a question, before acting)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: relation added to ask-before-acting-when-ambiguous (partial overlap)
- 2026-11-15 s1: overlaps turned into parent of ask-before-acting-when-ambiguous; project content moved to consumption layer
