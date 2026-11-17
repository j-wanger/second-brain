---
name: A 64k context cap with compaction lowered medal rate, within noise
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Capping context at 64k with compaction lowered any-medal rate from 57.5% to 50.0%, with overlapping CIs.

## Sources
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: Appendix C.7

## History
- 2026-11-16 b61: created from Apple's minimal ML-engineering harness paper
