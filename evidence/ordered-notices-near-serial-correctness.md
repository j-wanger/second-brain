---
name: Rank-ordered notices neared serial correctness faster than locks or aborts
kind: finding
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: evidence+}
---
On ten hand-built contended pairs, uncoordinated agents passed 13%. MTPO came within 5% of serial correctness, 1.4x faster, about 1.15x serial tokens; 2PL had 0.81 deadlocks per trial, OCC 0.95 aborts and 1.83x tokens.

## Sources
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent Sec. 7; one cheap model, author-written invariants, no public code; the 5% miss is agents misjudging a notification

## History
- 2026-11-17 b75: created from CoAgent
