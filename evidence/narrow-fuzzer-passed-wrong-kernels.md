---
name: A fuzzer that varied only values passed wrong kernels
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
KernelBench's fuzzer varied input values but not shapes or memory layouts, so about 31% of kernels it graded correct were wrong.

## Sources
- notes/items/arxiv-org-abs-2507-02825.md: ABC Section 5
- notes/items/gh-uiuc-kang-lab-agentic-benchmarks.md: ABC repo README for KernelBench; the 31% figure is the README's claim, and its extra tests were model-written and hand-verified

## History
- 2026-11-16 b26: created from the ABC checklist paper
- 2026-11-16 b29: Sources line from the ABC repo; statement unchanged
