---
name: Prove the instrument scores a known-worse setup worse
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before trusting a benchmark comparison, run a canary: score a configuration known to be worse and require the instrument to see the difference.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: eval/bench/stats.py (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
