---
name: "Reference code helped spec writing only where docstrings were thin"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence-}
---
Showing the model the reference code made no significant difference to postcondition correctness on EvalPlus (p=0.42) but helped on Defects4J, where docstrings are thin. Bug-encoding was not measured.

## Sources
- notes/items/arxiv-org-abs-2310-01831.md: Tables 1-2; paired t-tests, weak design

## History
- 2026-11-16 b55: created, from the nl2postcond paper note
