---
name: Runtime-value debugging gained up to 9.8 points over no debugger
kind: finding
attached_to:
  - {to: debug-from-runtime-facts, as: evidence+}
---
Debugging from runtime values gave up to +9.8 points pass@1 over no debugger on HumanEval, MBPP and TransCoder, beating self-debugging with explanation or simulated trace.

## Sources
- notes/items/gh-floridsleeves-llmdebugger.md: paper Table 1 and 2 as summarised in the repo study; 2023-era models on single functions, an upper bound

## History
- 2026-11-16 b53: created from the LDB repo
