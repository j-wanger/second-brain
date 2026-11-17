---
name: "Score each correct check's kills and the union of all checks"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Credit kills only to checks that accept all correct behaviour. Score each such check by kills per buggy input and per buggy program, and the set by a union score: do all correct checks together kill every buggy program?

## Sources
- notes/items/gh-microsoft-intent-formalization.md: FSE'24 run_postcondition_evaluation.py summaryStats
- notes/items/arxiv-org-abs-2609-22220.md: any input suite that makes the correct kernel fail is blocklisted and its kills discarded

## History
- 2026-11-16 b28: created, from intent-formalization
- 2026-11-16 b56: Sources line from the KernelBench checker study; statement unchanged
