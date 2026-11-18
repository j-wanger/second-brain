---
name: Fall back to the failed assertion and real output when no trace
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
When a runtime trace cannot be produced (timeout, execution failure, parse failure or no blocks), give the model plain feedback instead: the failed assertion and the real execution output.

## Sources
- sources/repos/FloridSleeves__LLMDebugger.md: py_generate.py ldb_debug; the fallback path is not measured separately

## History
- 2026-11-17 b94: created from the LDB repo note
