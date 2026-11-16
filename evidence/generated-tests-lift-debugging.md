---
name: Filtered generated tests lifted a debugger well above no tests
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
GPT-4o as debugger scored 59.7 with trained-generator tests, 45.9 with prompted tests and 34.7 with no tests, all under the vote and backtracking guards.

## Sources
- notes/items/arxiv-org-abs-2502-01619.md: UTDebug Table 5; HumanEval/MBPP single-function problems, the debugger sees the function

## History
- 2026-11-16 b13: created from UTGen/UTDebug
