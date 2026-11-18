---
name: A grader mutation operator declines when it cannot prove its mutant
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Each operator that mutates a passing output declines when it cannot prove the mutant is wrong, or still right, for that case, so the report never accuses a check falsely.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut/operator.py and operators.py, 25 operators; one author, 4 stars

## History
- 2026-11-16 b27: created from evalmut
- 2026-11-17 b122: Sources line from the evalmut repo note
- 2026-11-17 f-b122: verifier b122 (log 17002): evalmut repo Sources line removed; the earlier evalmut line already cites operator.py and operators.py for this technique
