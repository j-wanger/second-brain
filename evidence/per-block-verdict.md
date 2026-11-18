---
name: Ask a verdict for each executed block before regenerating
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Before regenerating code, have the model return a JSON verdict per executed block (block, correct, explanation) against the task intent; a parse failure counts as incorrect.

## Sources
- notes/items/arxiv-org-abs-2402-16906.md: section 2.3; not separated from the trace in ablations
- notes/items/gh-floridsleeves-llmdebugger.md: ldb_debug in generators/py_generate.py; the format is not ablated alone
- sources/repos/FloridSleeves__LLMDebugger.md: py_generate.py prompt asks per-block JSON with keys block, correct, explanation, with two example answers

## History
- 2026-11-16 b49: created from LDB
- 2026-11-16 b53: Sources line from the LDB repo
- 2026-11-17 b94: Sources line from the LDB repo note
