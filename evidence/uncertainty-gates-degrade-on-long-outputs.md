---
name: Self-assessed retrieval need degraded on long outputs
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Gates that judge retrieval need from the model's own uncertainty (entropy, lowest token probability) degraded as outputs got longer, and calibration was poor for long function completions judged by unit tests.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Appendix C and Section E.1

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
