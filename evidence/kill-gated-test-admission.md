---
name: Code filters between generating agents, admission by a unique kill
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Between model steps keep a mutant only if it builds, passes the existing tests and differs from the original; keep a test only if it builds, repeatedly passes on the original and kills a mutant no existing test kills.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: ACH Section 3

## History
- 2026-11-16 b25: created from ACH
