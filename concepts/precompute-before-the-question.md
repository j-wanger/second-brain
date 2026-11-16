---
name: Digest the context before the question arrives
aliases: [sleep-time compute, offline context digest]
kind: process
parent: null
io: {input: "context known ahead (docs, code, intent) + example questions of the expected kind", operation: idle-time pass precomputes likely inferences, output: digest given to the answering agent}
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: capture-now-organize-later, type: overlaps, why: "shared: a separate, later pass turns raw material into notes; differs: this works on context before any question, steered by expected questions, to cut answer cost"}
  - {to: freeze-memory-before-scoring, type: supports, why: the digest writer must not see graded material}
---
When the context is known before the question, spend idle time turning it into a digest of likely-needed inferences, steered by example questions. The later answer is cheaper.

## Implementations
- notes/items/arxiv-org-abs-2504-13171.md: Letta sleep-time agent rewrites a shared 5000-char memory block via rethink_memory before the query

## History
- 2026-11-15 b1: created from sleep-time compute, partial overlap with capture-now-organize-later
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub wasted-model-calls
