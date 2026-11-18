---
name: Phase-loaded skill kernels kept behaviour at a quarter of the size
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Cutting two large skills to phase-loaded kernels (31,069 to 6,899 bytes; 27,859 to 7,029) kept behaviour: 83 of 97 graded host-cells passed on three hosts, with no failure classed as a restructure regression.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: mostly one trial per cell; weaker model tiers and the truncation path unexercised; rubrics corrected once after audits

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
