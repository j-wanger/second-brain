---
name: Runtime-trace debugging edged past self-debugging on a strong model, not a weak one
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: mixed}
---
On one model, trace-based debugging reached 82.9 on HumanEval against a 73.8 seed and 81.1 for the best self-debug variant; MBPP 76.0 against 67.6 and 74.4. A weaker code model gained almost nothing (39.0 to 39.6).

## Sources
- notes/items/arxiv-org-abs-2402-16906.md: Table 1; 1-2 points over self-debug, 2023-era models
- notes/items/gh-floridsleeves-llmdebugger.md: the repo study of the same paper reports up to +9.8 points pass@1 over no debugger, an upper bound with 2023-era models on single functions

## History
- 2026-11-16 b49: created from LDB
- 2026-11-16 f-b53: Sources line from the LDB repo study (verifier b53, log 7974), replacing the rival item runtime-trace-beat-no-debugger
- 2026-11-18 x: attached both for and against self-correction-needs-external-signal; now one mixed attachment (owner ruling: mixed type)
