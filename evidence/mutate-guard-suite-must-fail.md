---
name: Mutate the guard one change at a time and require its tests to fail
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Copy the guard, apply one textual mutation at a time, run its test suite against the copy and require it to fail, since a test that a guard blocks passes trivially against code that blocks everything.

## Sources
- sources/repos/PrimeFoldTools__Andon.md: scripts/mutation_check_tool_evidence.py over claim_check_hook.py

## History
- 2026-11-17 b102: created from the Andon repo study
