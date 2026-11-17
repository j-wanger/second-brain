---
name: Drop impossible checks by spec rule, not by the model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Validate each check against the spec's response schema before calling the service, and drop impossible checks (unknown fields, missing path parameters, self-comparisons) by rule, so each removal traces to a spec rule.

## Sources
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: agent/lint.py (D-29, D-40)
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: decision log D-29; one static repair round before any run, since errors found without calling the service cannot teach the model a bug

## History
- 2026-11-16 b57: created from requirements-as-the-oracle
- 2026-11-17 b105: Sources line from the Requirements-as-the-Oracle repo study
