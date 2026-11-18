---
name: Ported eval assertions scored under half on grader mutation
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Under grader mutation, ported promptfoo assertions scored 45.5% (5 of 11 applied operators, 79 not applicable), with negation blindness in contains checks.

## Sources
- notes/items/gh-egnaro9-evalmut.md: external/FINDINGS.md; ports by the author, not promptfoo itself; one-author repo
- sources/repos/egnaro9__evalmut.md: external/FINDINGS.md: 6 holes (2 vacuous, 2 blind, 2 coverage-gap); identical across 3 runs; regex and equals were sound

## History
- 2026-11-16 b27: created from evalmut
- 2026-11-17 b122: Sources line from the evalmut repo note
