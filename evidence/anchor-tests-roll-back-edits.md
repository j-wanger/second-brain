---
name: Roll back a repair that breaks an already passing test
kind: technique
attached_to:
  - {to: revise-self-tests-or-code, as: technique}
---
After public tests pass, fix model-generated tests one at a time; tests already passing become anchors, and an edit that breaks an anchor or fails to fix its target test is rolled back to the saved prompt and code.

## Sources
- sources/repos/NovaSky-AI__SkyThought.md: live_code_bench_program.py anchor checks in the S* self-debug loop; unmeasured

## History
- 2026-11-17 b100: created from the SkyThought repo study
