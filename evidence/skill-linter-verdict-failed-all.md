---
name: A skill linter's verdict failed every skill its score passed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A static skill linter scored all nine agent skills 85.5 to 88.0 against its floor of 70, yet its own overall verdict failed every one on two validators, so as a gate it would block every skill change.

## Sources
- sources/repos/enes-alatas__spool.md: SkillEvaluator v0.8.0 tier 1, one probe on one ubuntu-24.04 runner

## History
- 2026-11-17 b123: created from the spool repo study
