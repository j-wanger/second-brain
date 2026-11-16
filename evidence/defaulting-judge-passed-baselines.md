---
name: A silently defaulting judge passed every baseline
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
A harness defect let a model judge silently fall back to a default verdict, giving baselines an implausible 100% pass.

## Sources
- notes/items/neurips-cc-virtual-2026-172912.md: found by the authors while auditing their own score

## History
- 2026-11-16 b12: created from the persistent constraint compliance audit
