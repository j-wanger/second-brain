---
name: Digest the context before the question arrives
aliases: [sleep-time compute, offline context digest]
kind: process
io: {input: "context known ahead (docs, code, intent) + example questions of the expected kind", operation: "idle-time pass precomputes likely inferences", output: "digest given to the answering agent"}
state: proposed
hubs:
  - {hub: agent-cost-latency, edge: used_for, part: "moving reasoning tokens out of the critical path", conditions: "questions predictable from context; many queries share one context; low test-time budget. At high budgets the primed agent over-edits and loses precision", evidence: "~5x fewer test tokens at equal accuracy on synthetic math; SWE-Features helps only at low budget", cost: "one offline pass per context"}
  - {hub: na-na, edge: applies_to, part: "gene: pre-step writes a risk digest of module intent and interface for track T; repo digest per module for track B", conditions: "a test designer's question (which bugs) is not predictable from the interface", evidence: "proposed", cost: "about a day of harness work"}
relations:
  - {to: capture-now-organize-later, type: overlaps, why: "shared: a separate, later pass turns raw material into notes; differs: this works on context before any question, steered by expected questions, to cut answer cost"}
  - {to: freeze-memory-before-scoring, type: supports, why: "the digest writer must not see graded material"}
---
When the context is known before the question, spend idle time turning it into a digest of likely-needed inferences, steered by example questions. The later answer is cheaper.

## Implementations
- notes/items/arxiv-org-abs-2504-13171.md: Letta sleep-time agent rewrites a shared 5000-char memory block via rethink_memory before the query

## History
- 2026-11-15 b1: created from sleep-time compute, partial overlap with capture-now-organize-later
