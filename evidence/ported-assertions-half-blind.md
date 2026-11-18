---
name: Ported eval assertions scored under half on grader mutation
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Under grader mutation, ported promptfoo assertions scored 45.5% (5 of 11 applied operators, 79 not applicable), with negation blindness in contains checks.

## Sources
- notes/items/gh-egnaro9-evalmut.md: external/FINDINGS.md; ports by the author, not promptfoo itself; one-author repo

## History
- 2026-11-16 b27: created from evalmut
- 2026-11-17 b122: Sources line from the evalmut repo note
- 2026-11-17 f-b122: verifier b122 (log 17006): evalmut repo Sources line removed; the earlier evalmut line already cites the same external/FINDINGS.md result
