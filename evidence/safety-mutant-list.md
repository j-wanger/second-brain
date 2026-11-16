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

## History
- 2026-11-16 b26: created from SWE-Mutation
