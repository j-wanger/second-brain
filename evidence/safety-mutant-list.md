---
name: Keep a short list of safety mutants each guard test must kill
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
List a few safety mutants, each naming one guard line, its replacement and the test that must fail; run them before review of any change that removes tests, so a deleted guard test shows.

## Sources
- notes/items/arxiv-org-abs-2605-22175.md: the note's proposal after a test-reduction build cut a guard test that only a reviewer caught; benefit inferred
- notes/items/arxiv-org-abs-2605-22175.md: store each mutant as one find-and-replace pair, not a unified diff, so it survives nearby edits and a miss fails loudly (inferred)
- notes/items/doi-org-10-1145-2635868-2635921.md: make safety lines the only adequate requirement in a test cut: one hand-written mutant per guard, and the cut lands only if kept tests still kill each (proposed; one hand use on a cut guard)

## History
- 2026-11-16 b26: created from SWE-Mutation
- 2026-11-16 b35: Sources line added from the test-suite reduction trade-offs paper
