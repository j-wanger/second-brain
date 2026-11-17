---
name: Flag a run whose session log shows a model other than the expected one
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
After each case, scan the archived session transcript for model IDs other than the expected one and flag the case, so a silent provider fallback does not mix another model into per-model results.

## Sources
- sources/repos/UCSC-VLAA__CIK-Bench.md: test_harness/run.py check_session_model, result field model_fallback; unmeasured

## History
- 2026-11-17 b107: created from the CIK-Bench repo study
