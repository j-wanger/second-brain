---
name: File a defect only with a failing test
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
File a candidate defect only once a failing test reproduces it on the running product; on one product the funnel ran from 1,170 candidates to 280 reproduced to 151 filed.

## Sources
- notes/items/heal-dev-benchmark.md: Heal's runtime hunter; one product, vendor-reported

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark
