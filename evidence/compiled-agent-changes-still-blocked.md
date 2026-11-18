---
name: Agent changes that built still carried blocking defects
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In calibration runs, three of five agent changes that compiled and consolidated correctly still had defects a reviewer would block; one reviewer claimed a compile error the build refuted; three build failures were cache artifacts.

## Sources
- sources/repos/perplexityai__SPACE.md: references/method.md; calibration runs only; the authors' rule is to attribute every failure before it enters a rate

## History
- 2026-11-18 b148: created from the SPACE repo study
