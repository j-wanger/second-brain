---
name: Selecting by generated-test agreement raised first-answer accuracy
kind: finding
attached_to:
  - {to: coverage-then-selection, as: evidence+}
---
Selecting among about 100 samples by agreement with model-written tests raised HumanEval pass@1 with code-davinci-002 from 47.0% to 65.8%; MBPP rose 9.6 points, and smaller models gained 4-13 points. Measured on short standalone functions.

## Sources
- notes/items/arxiv-org-abs-2207-10397.md: CodeT Tables 2-3; may not carry to stateful modules or costly agentic runs (the note's caveat)

## History
- 2026-11-17 b74: created from CodeT
