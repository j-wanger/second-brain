---
name: "Real public-test feedback beat adding model-written tests"
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
In the debug loop, feeding back only real public-test results worked best; adding model-generated tests did not help consistently, and gains plateaued after 2-3 rounds.

## Sources
- notes/items/arxiv-org-abs-2502-14382.md: Section 5.3 ablation; single run, no variance

## History
- 2026-11-16 b55: created, from the S* paper note
