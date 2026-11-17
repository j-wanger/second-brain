---
name: "Run each mutant only on its own bug-revealing inputs"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When checking whether a spec kills a mutant, run the mutant only on the inputs where it gives a wrong output, which keeps the kill check cheap.

## Sources
- notes/items/arxiv-org-abs-2310-01831.md: run_postcondition_evaluation.py check_postcondition_kills, unique_bopi

## History
- 2026-11-16 b55: created, from the nl2postcond paper note
