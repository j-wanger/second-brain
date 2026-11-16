---
name: Build a fresh memory per target, scoped to one repository and time cut
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Scope each memory instance to one repository and a temporal cut point, build a fresh instance per target, and admit only earlier history from that repository; the target's gold patch and tests never enter the fed data.

## Sources
- notes/items/arxiv-org-abs-2609-23570.md: sec. 3.2; temporal cut by issue number; memory systems plug in through add and search calls that take the scope

## History
- 2026-11-16 f-b18: created (verifier b18: a technique for freeze-memory-before-scoring that had been folded into an unrelated finding's Sources line)
