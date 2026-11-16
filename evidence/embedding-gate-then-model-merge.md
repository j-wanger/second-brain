---
name: Gate duplicate checks by embedding, then let a model decide the pair
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Deduplicate learned rules in two steps: embedding cosine at 0.85 picks candidate pairs, then a model decides merge or keep, and that decision is remembered per pair so it is not asked again.

## Sources
- notes/items/gh-kayba-ai-agentic-context-engine.md: deduplication module defaults (unmeasured)

## History
- 2026-11-16 b31: created from the Agentic Context Engine repo
