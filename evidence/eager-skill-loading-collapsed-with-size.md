---
name: Eager skill loading picked worse as the library grew
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: small-always-loaded-layer, as: evidence+}
---
With every skill body loaded, success fell fast with library size (Qwen3-14B from 1.00 at 5 skills to 0.13 at 50), failing mostly on wrong skill names caused by hard distractors.

## Sources
- notes/items/arxiv-org-abs-2609-35692.md: Table 1; 72 correlated rollouts per cell (24 tasks x 3 seeds); only token savings were significance-tested

## History
- 2026-11-17 b81: created from the progressive-disclosure skills report
