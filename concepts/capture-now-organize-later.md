---
name: Capture now, organize later
aliases: [reflection pass, consolidation]
kind: process
io: {input: "raw session logs", operation: "later consolidation pass, triggered offline or by an event (step count, compaction)", output: "organized notes"}
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "when to write memory", conditions: null, evidence: article, cost: null}
  - {hub: knowledge-wiki, edge: applies_to, part: "episodic log + consolidate", conditions: null, evidence: article, cost: null}
relations:
  - {to: induce-routines-from-successes, type: overlaps, why: "shared: a later pass over logged runs produces notes; differs: that one keeps only successes and outputs abstract procedures"}
  - {to: precompute-before-the-question, type: overlaps, why: "shared: a separate, later pass turns raw material into notes; differs: that one digests context before a question to cut answer cost"}
  - {to: memory-pressure-warning, type: contrasts, why: "that one forces capture at a context threshold; this one defers organizing to a later pass"}
---
Recording and organizing are separate jobs done at separate times. Capture cheaply while working; organize in a later pass.

## Implementations
- Article: dreaming runs offline over logs
- knowledge-wiki: append-only episodic log; consolidate and absorb skills run later
- notes/items/arxiv-org-abs-2310-08560.md: letta-code runs a reflection pass on step count or a compaction event

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with letta-code; io now names event triggers, not only offline
