---
name: A merge tool's perfect headline came from its own scenarios; real replay showed regressions
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A merge tool scored 31 of 31 on its own hand-made scenarios, but replaying 4,971 real file merges gave 344 wins and 86 regressions against git, with 33 to 72% human match.

## Sources
- notes/items/gh-ataraxy-labs-weave.md: weave README and stats; self-reported, unverified
- sources/repos/Ataraxy-Labs__weave.md: README replay of the first 500 merge commits of five repos; cross-run comparisons indicative only, and the diff3 baseline differs from git merge-file in some cases

## History
- 2026-11-17 b82: created from the weave repo study
- 2026-11-17 b88: Sources line from the weave repo copy; statement unchanged
