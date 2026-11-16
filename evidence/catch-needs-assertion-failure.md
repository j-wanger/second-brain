---
name: "Count a catch only from an assertion failure"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count a test as catching a bug, as a kill or a reproduction, only when an assertion fails. A test that is absent, fails to import or crashes goes to its own bucket; otherwise a crash scores as a catch.

## Sources
- notes/items/gh-logic-star-ai-swt-bench.md: SWT-Bench counts a test absent before the fix as failing, so one that cannot import on buggy code scores fail-to-pass
- notes/items/gh-mizchi-mutator.md: mutator's classify.ts counts a test file that fails to load as a kill (the case to avoid)
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes note: a stub that throws on misuse can look like a kill (inferred)

## History
- 2026-11-16 b28: created, from the SWT-Bench repo
- 2026-11-16 b28: Sources line added, from mutator
- 2026-11-16 b28: Sources line added, from Descartes
