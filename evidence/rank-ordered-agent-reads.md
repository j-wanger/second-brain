---
name: Fix each agent's rank at launch and order reads and notices by it
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
Give each concurrent agent a fixed rank at launch. Its reads see only writes from lower ranks, and change notices flow only from low to high rank, so the dependency graph cannot cycle; plain broadcast-on-write livelocks.

## Sources
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent MTPO, Sec. 5.2-5.3

## History
- 2026-11-17 b75: created from CoAgent
