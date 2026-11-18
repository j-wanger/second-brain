---
name: A one-sentence prompt change showed no effect at a near-ceiling score
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Adding one sentence asking for property tests was taken up in 3 of 3 runs but scored 0.989 against 0.991 without it; scores near 0.99 may have left no room to show a difference (the note's inference).

## Sources
- notes/items/gh-keyboardsamurai-mutagate.md: mutagate docs, 3 vs 3 runs; the ceiling reading is the note's inference
- sources/repos/keyboardsamurai__mutagate.md: docs/validation.md, @given in 3 of 3 variant runs and 0 of 3 baseline, mean 0.989 against 0.991, variant runs about 1.6x the wall time; every run carried recovered-error warnings

## History
- 2026-11-16 b53: created from mutagate
- 2026-11-16 f-b53: statement hedged (verifier b53, log 7996): the ceiling reading is the note's inference, not a measured fact
- 2026-11-18 b135: Sources line from the mutagate repo study; statement unchanged
