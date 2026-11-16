---
name: Loading skill blocks on demand cut input with no detected outcome loss
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
Fetching skill blocks on demand cut effective input 63% and 73% on two long-skill benchmarks (stub plus fetch 53% and 67%); no outcome difference was detected (all Holm p = 1.0), not proof of equivalence.

## Sources
- notes/items/arxiv-org-abs-2608-14943.md: one run per arm, one endpoint, hand-chosen block boundaries; missed or wrong loads and latency not measured

## History
- 2026-11-16 b30: created from Skill Blocks
