---
name: In a six-pair check, admission passed every pair and serial four
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
In a preliminary six-pair check with one coder seed, pair pass was 2/6 for unconstrained parallel agents, 6/6 with static pre-write admission, 3/6 with dynamic admission and 4/6 when always serial.

## Sources
- sources/repos/SkeinRank__claim-plane.md: paper_6pair reference_summary.json; oracle-localized context; API calls ran in sequence, so the parallel arm is logical only; live model drift possible
- conflicts with: static-admission-matched-serial

## History
- 2026-11-17 b105: created from the Claim Plane repo study
