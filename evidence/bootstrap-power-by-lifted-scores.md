---
name: Check run count with a bootstrap power estimate on lifted scores
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
To check whether there are enough runs, lift one system's scores by 1.25x in a sign-safe way, resample both 5000 times, and report the share of significant tests; low power means collect more runs.

## Sources
- sources/repos/Kaleidophon__deep-significance.md: deepsig/sample_size.py; the README suggests a power of about 0.8 (unmeasured)

## History
- 2026-11-17 b97: created from the deep-significance repo study
