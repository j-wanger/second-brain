---
name: "Optimizing demos beat optimizing instructions"
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
With a Llama-3-8B task model, demo-only optimization beat instruction-only in all tasks but one, and joint instruction-plus-demo optimization won 5 of 7 tasks.

## Sources
- notes/items/arxiv-org-abs-2406-11695.md: Table 2, 5 runs, Wilcoxon tests; short-output QA and classification

## History
- 2026-11-16 b55: created, from the MIPRO paper note
