---
name: Keep a written list of mutations never to make
status: dropped
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Write down the mutations a catalogue never makes because they are likely equivalent or uncompilable, each with its reason, such as never swapping == to < where unsigned comparisons against zero would give false positives.

## Sources
- notes/items/gh-sourcefrog-cargo-mutants.md: cargo-mutants book/src/mutants.md; also never |= to ^=, which agree when bits start at zero

## History
- 2026-11-17 b71: created from cargo-mutants
- 2026-11-17 f-b71: dropped (verifier b71, log 11028): equivalent-pattern-prefilter already states the technique; the cargo-mutants line moved there as a Sources line
