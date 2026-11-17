---
name: Say it is missing instead of inventing it
aliases: [abstention, premise awareness]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
  - {hub: stale-or-conflicting-facts, role: also}
relations:
  - {to: grader-surfaces-uncertainty, type: overlaps, why: "shared: say it is unknown rather than invent; differs: that one is the grader"}
---
When needed information was never given or a premise is false, the agent should say so rather than invent. Knowing a fact changed does not stop agents accepting a question that assumes the old one.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval scores abstention on false-premise questions as a separate ability
- notes/items/arxiv-org-abs-2605-06527.md: STALE Premise Resistance asks questions that assume an outdated state; CUPMem extracts the query's presupposed states and blocks stale ones
- notes/items/arxiv-org-abs-2603-13258.md: MemCoder note: when a reproduction test does not fail on the base code, the tester says so instead of inventing advice (adaptation, unmeasured)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: relation added to ask-before-acting-when-ambiguous (partial overlap)
- 2026-11-15 b2: overlap added to grader-surfaces-uncertainty
- 2026-11-15 b2: refined with STALE; added that recognising a change does not carry over to rejecting a false premise
- 2026-11-15 s1: overlaps turned into parent of ask-before-acting-when-ambiguous; project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub missing-information, also stale-or-conflicting-facts
- 2026-11-16 b50: refined with MemCoder; statement unchanged
