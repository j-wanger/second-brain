---
name: A memory store's build cost more than a full-context run
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: precompute-before-the-question, as: evidence-}
  - {to: memory-must-beat-raw-history, as: mixed}
---
Mem0's build alone cost more than a whole full-context rollout ($25.88 vs $17.84 on Opus) and paid back only after 372 to 596 questions on the same history.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: MemoryTax §3; list prices, no cache discounts in agent cost, one conversation

## History
- 2026-11-16 b59: created from MemoryTax
- 2026-11-19 f-b168: verifier b168 (log 22418): attached to memory-must-beat-raw-history as mixed: the build cost more than a full-context run and paid back only after 372 to 596 questions, which bounds the 'can pay in cost' clause while showing it can pay at volume
