---
name: Say it is missing instead of inventing it
aliases: [abstention, premise awareness]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "questions whose answer was never stored", conditions: null, evidence: "LongMemEval abstention category (30 false-premise questions); STALE premise resistance near zero for most models (Gemini-3.1-pro 30% vs 92% recognition); blocking stale presuppositions at query time 0% to 75-78%", cost: "a presupposition check per query"}
relations:
  - {to: grader-surfaces-uncertainty, type: overlaps, why: "shared: say it is unknown rather than invent; differs: that one is the grader"}
---
When needed information was never given or a premise is false, the agent should say so rather than invent. Knowing a fact changed does not stop agents accepting a question that assumes the old one.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval scores abstention on false-premise questions as a separate ability
- notes/items/arxiv-org-abs-2605-06527.md: STALE Premise Resistance asks questions that assume an outdated state; CUPMem extracts the query's presupposed states and blocks stale ones
- child: ask-before-acting-when-ambiguous (say so as a question, before acting)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: relation added to ask-before-acting-when-ambiguous (partial overlap)
- 2026-11-15 b2: overlap added to grader-surfaces-uncertainty
- 2026-11-15 b2: refined with STALE; added that recognising a change does not carry over to rejecting a false premise
- 2026-11-15 s1: overlaps turned into parent of ask-before-acting-when-ambiguous; project content moved to consumption layer
