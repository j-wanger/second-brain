---
name: Several review tools together found more than the best one
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: union-of-checkers-catches-more, as: evidence+}
---
Four code-review tools solved 32.1%, 24.8%, 23.1% and 20.1% of hidden tests derived from human comments; the union of all four reached 41.5%, so their misses only partly overlap.

## Sources
- notes/items/arxiv-org-abs-2603-23448.md: c-CRAB Table 5; 184 PRs and 234 comments, mostly Python

## History
- 2026-11-16 b17: created from c-CRAB
- 2026-11-16 b25: also attached to the new idea union-of-checkers-catches-more, which states what its union result shows
