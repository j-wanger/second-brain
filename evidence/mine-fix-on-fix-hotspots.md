---
name: "Rank modules by fixes that fix earlier fixes"
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
Mine history for fix-on-fix loops: blame each fix's changed lines to the commit that introduced them, skip mechanical commits touching over 30 files, and rank modules by a score weighting fix-on-fix and reverts 3x.

## Sources
- sources/repos/pnpm__pnpm.md: defect-hotspots skill, hotspots.mjs MECHANICAL_FILE_COUNT = 30 and the score formula; unmeasured

## History
- 2026-11-18 b149: created from the pnpm repo study
