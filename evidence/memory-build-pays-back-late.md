---
name: A memory store's build cost more than a full-context run
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: precompute-before-the-question, as: evidence-}
---
Mem0's build alone cost more than a whole full-context rollout ($25.88 vs $17.84 on Opus) and paid back only after 372 to 596 questions on the same history.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: MemoryTax §3; list prices, no cache discounts in agent cost, one conversation

## History
- 2026-11-16 b59: created from MemoryTax
