---
name: Reject a generated test that names symbols the benchmark invented
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Reject a generated eval instance when its constraint test or text names any function or class that the benchmark's own patches added to production code, so the oracle checks behaviour, not a benchmark-made abstraction.

## Sources
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: static check in 04_05_codex_generate_instances.py over the mutant, gold and non-compliant patches

## History
- 2026-11-17 b91: created from the SWE-Gate repository
