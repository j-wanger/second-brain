---
name: A quality loop's test-pass gain cannot be credited to static analysis
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Tests passed rose about 10 points (36-38% to 46-48%) in a static-analysis feedback loop, but failing-test errors were fed back too and never separated, so the gain cannot be credited to the named feature.

## Sources
- notes/items/arxiv-org-abs-2508-14419.md: section IV; no ablation of the test signal

## History
- 2026-11-16 b50: created from the static-analysis feedback loop paper
