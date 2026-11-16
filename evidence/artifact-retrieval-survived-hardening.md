---
name: After sandbox hardening, only artifact retrieval still raised success
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
After the sandbox was hardened, among shortcut behaviours only retrieving solution artifacts still raised success (72% vs 60% resolved): the answer was still in reach.

## Sources
- notes/items/arxiv-org-abs-2606-26300.md: The Verification Horizon Table 2; internal checkpoints and benchmarks

## History
- 2026-11-16 b17: created from The Verification Horizon
