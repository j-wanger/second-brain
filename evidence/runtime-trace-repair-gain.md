---
name: Runtime-trace debugging edged past self-debugging on a strong model, not a weak one
kind: finding
attached_to:
  - {to: debug-from-runtime-facts, as: evidence+}
  - {to: debug-from-runtime-facts, as: evidence-}
---
On one model, trace-based debugging reached 82.9 on HumanEval against a 73.8 seed and 81.1 for the best self-debug variant; MBPP 76.0 against 67.6 and 74.4. A weaker code model gained almost nothing (39.0 to 39.6).

## Sources
- notes/items/arxiv-org-abs-2402-16906.md: Table 1; 1-2 points over self-debug, 2023-era models

## History
- 2026-11-16 b49: created from LDB
