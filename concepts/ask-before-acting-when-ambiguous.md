---
name: Ask before acting when the task is ambiguous
aliases: [clarifying question, pre-action query]
kind: pattern
parent: abstain-when-unsupported
hubs:
  - {hub: agent-loop-control, edge: used_for, part: "when to hand control back with a question instead of acting", conditions: "adds little once memory exists; confident stale notes stop the agent asking", evidence: "PAHF: pre-action adds 1 to 3 points over post-action alone; pre-only fell below no memory after preferences changed; VitaBench 2.0: tasks needing a clarifying question score ~27 vs ~45, agents act on incomplete information", cost: "human attention per question"}
relations:
  - {to: drop-stale-before-exposure, type: contrasts, why: "stale confident memory suppresses the question"}
---
Before acting on an ambiguous task, raise the gap as one question aimed at a specific unknown, not a generic one, and store the answer. It helps least once notes exist, because confident notes stop the agent asking.

## Implementations
- notes/items/arxiv-org-abs-2602-16173.md: PAHF agent may answer "Ask human", then stores the Q&A as a one-sentence note
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench credits only questions that target a specific hidden intent; a generic 'any other preferences?' earns nothing
- bound: notes/items/arxiv-org-abs-2605-14678.md: pi-Bench gives a targeted question the same credit as finding the need unasked, hiding the cost of asking
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 tasks that need a clarifying question; agents mostly act without asking

## History
- 2026-11-15 b2: created from PAHF, partial overlap with abstain-when-unsupported
- 2026-11-15 s1: overlaps turned into parent (asking is one way of saying the information is missing); statement cut to what it adds
- 2026-11-15 b3: refined with pi-Bench; statement adds that the question targets a specific unknown, since generic questions surface nothing
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; agents skip the question by default
