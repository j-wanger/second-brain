---
name: Trace a failing run as basic blocks with variable values
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Split the function into basic blocks by its control flow graph, run one failing test, record every variable after each block, cutting values to 100 characters and keeping the first 5 and last 5 blocks when there are over 10.

## Sources
- notes/items/arxiv-org-abs-2402-16906.md: section 2.2-2.3, tracer.py; Python only
- notes/items/gh-floridsleeves-llmdebugger.md: tracer.py and py_generate.py; caps of 10 blocks, 30 lines or a 30-line window keep the first and last halves
- sources/repos/FloridSleeves__LLMDebugger.md: caps of 10 blocks, 30 lines, or a 30-line function trace cut to first and last 15; values of 100+ characters keep first and last 50

## History
- 2026-11-16 b49: created from LDB
- 2026-11-16 b53: Sources line from the LDB repo
- 2026-11-17 b94: Sources line from the LDB repo note
