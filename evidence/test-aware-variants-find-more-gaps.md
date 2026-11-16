---
name: Test-aware model variants found far more weak tests than operators
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
385 of 500 SWE-bench instances (77%) had a wrong variant that passed every original test; operator mutants found such gaps in only 50 instances (10%), test-aware model-written variants in 380 (76%).

## Sources
- notes/items/arxiv-org-abs-2604-01518.md: PROBE section 4; one model family, Python only, SWE-bench only

## History
- 2026-11-16 b26: created from PROBE
