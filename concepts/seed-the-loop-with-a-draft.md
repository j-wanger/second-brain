---
name: Start an agent loop from a cheap one-shot draft
aliases: [seed draft, warm start from a zero-shot output]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: build-on-the-surviving-parent, type: overlaps, why: "shared: the loop improves an existing artifact instead of starting over; differs: there each round inherits the best candidate, here the first round inherits a one-shot draft"}
---
Before an iterative agent loop, have one plain model call produce a draft output, and let the loop repair and extend it.

## Implementations
- notes/items/arxiv-org-abs-2503-14713.md: TestForge starts its OpenHands loop from a zero-shot GPT-4o test file when one exists

## History
- 2026-11-17 b79: created from TestForge; no idea covered seeding an agent loop with a one-shot draft
- 2026-11-17 f-b79: statement reworded (verifier b79, log 12100): the mechanism sentence ('starting from nothing spends the loop's turns rebuilding what one call gives') is not in the source, which reports only the ablation
