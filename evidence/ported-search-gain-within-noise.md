---
name: A ported harness search's gain was within noise
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A port of a harness-search recipe on a Terminal-Bench subset went from a 20/60 baseline to 23/60 for the best selected candidate, with two repeats and no significance stated; the original measured 24/60 and selected nothing.

## Sources
- notes/items/gh-human-agent-society-reef.md: recipes/meta_harness README; the note reads the 3-point gain as within noise (inferred)

- sources/repos/Human-Agent-Society__reef.md: recipes/meta_harness/RESULTS.md; the same baseline scored 20/60 and 24/60 in the two arms, and a fresh remeasurement gave 22/60 vs 21/60, on the same tasks, not held out
## History
- 2026-11-16 b21: created from Reef
- 2026-11-17 b95: Sources line from the Reef repo study
