---
name: Widen retrieval on each repeated call, with a call limit
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
When the agent calls memory search itself, return top_k = 8 on the first call and 8n on the nth, and stop within about 3 calls.

## Sources
- notes/items/arxiv-org-abs-2603-13258.md: MemCoder refiner prompt, Appendix C

## History
- 2026-11-16 b50: created from MemCoder
