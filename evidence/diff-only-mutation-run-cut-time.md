---
name: Mutation testing only a change's lines cut one run about tenfold
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On one commit, running and reporting only the diff's mutants took 105 s with 4 mutants run, against 1104 s with 493 in the comparison run; listed survivors went from 162 to 1.

## Sources
- sources/repos/mizchi__mutator.md: docs/benchmark.md; one commit, one run each; the note does not say what the comparison run covered

## History
- 2026-11-18 f-b142: created (verifier b142, missed, log 19303): the b142 resolver logged this measured result only as a store_gap; it makes the panel cheap enough for an agent loop, beside switch-mutants-in-one-build
- 2026-11-18 f-fix-b143: statement no longer calls the baseline 'the full run' and the Sources line no longer says 'a small TypeScript library', neither of which the note supports (verifier fix-b143, log 19716)
