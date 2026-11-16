---
name: "Even reference test patches carry tests that do not discriminate"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In a bug-reproduction benchmark, 11-18% of the tests in the human-written gold test patches passed both before and after the fix, so they could not tell buggy from fixed code.

## Sources
- notes/items/gh-logic-star-ai-swt-bench.md: SWT-Bench README table, paper Tables 2-3

## History
- 2026-11-16 b28: created, from the SWT-Bench repo
