---
name: Reflect in words after a failure
aliases: [verbal reinforcement, self-reflection]
kind: process
parent: null
io: {input: failed attempt + failure signal, operation: model writes a few sentences on why it failed, output: "diagnosis placed in the next attempt's context"}
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: memory-timing-schedule, type: overlaps, why: "shared: a failure triggers extra context for the retry; differs: this writes a fresh diagnosis, that one brings in stored memory (via memory-on-retry)"}
  - {to: self-correction-needs-external-signal, type: supports, why: reflection only helps when paired with a test signal}
---
After a failed attempt, have the agent write a short diagnosis of why it failed and give that, not the raw log alone, to the next attempt. Learning happens in the prompt, not the weights.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion writes a few sentences of first-person diagnosis after failed tests and puts it in the next retry's context

## History
- 2026-11-15 b1: created from Reflexion
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: overlap added to memory-on-retry (Compliance Trap)
- 2026-11-16 s2: hub review v2 applied (signed off): hub repeated-mistakes
