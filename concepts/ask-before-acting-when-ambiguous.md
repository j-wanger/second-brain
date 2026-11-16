---
name: Ask before acting when the task is ambiguous
aliases: [clarifying question, pre-action query]
kind: pattern
state: proposed
hubs:
  - {hub: agent-loop-control, edge: used_for, part: "when to hand control back with a question instead of acting", conditions: "adds little once memory exists; confident stale notes stop the agent asking", evidence: "PAHF: pre-action adds 1 to 3 points over post-action alone; pre-only fell below no memory after preferences changed", cost: "human attention per question"}
relations:
  - {to: abstain-when-unsupported, type: overlaps, why: "shared: notice missing information instead of guessing; differs: this asks for it, that one reports it missing"}
  - {to: drop-stale-before-exposure, type: contrasts, why: "stale confident memory suppresses the question"}
---
When the instruction and memory leave a task ambiguous, ask one question before acting and store the answer. It helps least once notes exist, because confident notes stop the agent asking.

## Implementations
- notes/items/arxiv-org-abs-2602-16173.md: PAHF agent may answer "Ask human", then stores the Q&A as a one-sentence note

## History
- 2026-11-15 b2: created from PAHF, partial overlap with abstain-when-unsupported
