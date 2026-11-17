---
name: Trace a failing run as basic blocks with variable values
kind: technique
attached_to:
  - {to: debug-from-runtime-facts, as: technique}
---
Split the function into basic blocks by its control flow graph, run one failing test, record every variable after each block, cutting values to 100 characters and keeping the first 5 and last 5 blocks when there are over 10.

## Sources
- notes/items/arxiv-org-abs-2402-16906.md: section 2.2-2.3, tracer.py; Python only
- notes/items/gh-floridsleeves-llmdebugger.md: tracer.py and py_generate.py; caps of 10 blocks, 30 lines or a 30-line window keep the first and last halves

## History
- 2026-11-16 b49: created from LDB
- 2026-11-16 b53: Sources line from the LDB repo
