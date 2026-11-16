---
name: Capture now, organize later
aliases: [reflection pass, consolidation]
kind: process
parent: null
io: {input: "raw session logs", operation: "later consolidation pass, triggered offline or by an event (step count, compaction)", output: "organized notes"}
hubs:
  - {hub: agent-memory, edge: used_for, part: "when to write memory", conditions: "organize rarely and in one pass: streamed consolidation after every batch degraded where one-shot did not", evidence: "article; memory-collapse study Static vs Stream regimes", cost: null}
relations:
  - {to: precompute-before-the-question, type: overlaps, why: "shared: a separate, later pass turns raw material into notes; differs: that one digests context before a question to cut answer cost"}
  - {to: memory-pressure-warning, type: contrasts, why: "that one forces capture at a context threshold; this one defers organizing to a later pass"}
---
Recording and organizing are separate jobs done at separate times. Capture cheaply while working; organize in a later pass.

## Implementations
- Article: dreaming runs offline over logs
- child: induce-routines-from-successes (organize only successful runs, into reusable lessons)
- notes/items/arxiv-org-abs-2310-08560.md: letta-code runs a reflection pass on step count or a compaction event
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: one-shot consolidation of the whole pool kept value; streaming updates lost it

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with letta-code; io now names event triggers, not only offline
- 2026-11-15 b2: refined with the memory-collapse study; statement unchanged; condition added that frequent organizing passes degrade memory
- 2026-11-15 s1: overlaps with induce-routines-from-successes turned into parent; project content moved to consumption layer
