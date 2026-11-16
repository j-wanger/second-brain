---
name: Use memory only after a memory-free attempt fails
aliases: [retry-on-fail, memory after failure]
kind: pattern
parent: memory-timing-schedule
hubs:
  - {hub: agent-memory, edge: used_for, part: "when to expose memory", conditions: "needs a failure signal from the environment and the budget for a second attempt", evidence: "Compliance Trap Table 7: retry-on-fail beats always-on helpful memory and closes 96-101% of the gap to a per-task schedule oracle (browser agents)", cost: "a second run on failed tasks"}
  - {hub: agent-self-correction, edge: used_for, part: "what to bring into the next attempt", conditions: null, evidence: "same", cost: null}
relations:
  - {to: experience-copying, type: supports, why: "keeps wrong memory away from tasks the agent would solve alone"}
  - {to: verbal-reflection-on-failure, type: overlaps, why: "shared: a failure triggers extra context for the retry; differs: that one writes a fresh diagnosis, this one brings in stored memory"}
---
The trigger is failure: run first with no memory, and retry with memory only if that attempt fails. Tasks the agent solves alone are never exposed to misleading memory.

## Implementations
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap retry-on-fail schedule, compared against always-on memory and a per-task oracle schedule

## History
- 2026-11-15 b3: created from the Compliance Trap as a child of memory-timing-schedule
