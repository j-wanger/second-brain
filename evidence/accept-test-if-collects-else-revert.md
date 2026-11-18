---
name: Keep a generated test only if the file still collects; one repair, then revert
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Accept a model-written test if the file still parses and test collection succeeds, failing tests included; otherwise make one repair call with the last 1500 characters of the error, and revert the file if that fails.

## Sources
- sources/repos/jmueducn__AdverTest.md: python_eval/enhance.py; reverts only on a collection or import error (unmeasured)

## History
- 2026-11-17 b134: created from the AdverTest repo study
