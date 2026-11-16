---
name: With the model fixed, harness choice moved cost more than success
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Across seven models and three harnesses, harness choice moved success by about ±2 points on SWE-bench Lite and ±5 on Terminal-Bench, while one harness cost about 2.0x another on SWE-bench Lite and 1.5x on Terminal-Bench.

## Sources
- notes/items/harnesstax-github-io.md: HarnessTax post; 30 tasks per benchmark, three runs each, bootstrap intervals; descriptive, no confirmatory test; both benchmarks public and may be in training data

## History
- 2026-11-16 b32: created from HarnessTax
