---
name: Runtime-value debugging gained up to 9.8 points over no debugger
status: dropped
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Debugging from runtime values gave up to +9.8 points pass@1 over no debugger on HumanEval, MBPP and TransCoder, beating self-debugging with explanation or simulated trace.

## Sources
- notes/items/gh-floridsleeves-llmdebugger.md: paper Table 1 and 2 as summarised in the repo study; 2023-era models on single functions, an upper bound

## History
- 2026-11-16 b53: created from the LDB repo
- 2026-11-16 f-b53: dropped as a rival copy of runtime-trace-repair-gain (verifier b53, log 7974); its source moved there as a Sources line, keeping that item's weak-model limit
