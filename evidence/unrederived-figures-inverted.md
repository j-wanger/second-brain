---
name: Published benchmark figures inverted when re-derived after 615 commits
kind: finding
attached_to:
  - {to: own-benchmark-errors-flatter, as: evidence+}
---
On an 88-bug injection benchmark, a tool's published per-bug output figure, never re-derived while 615 commits changed the harness, app and tool, inverted: published leaner at 4,134 B against 7,899 B, it measured 9,261 B against 5,849 B.

## Sources
- sources/repos/reticlehq__reticle.md: bench/FALSE-GREEN-SCORECARD.md; detection itself moved little (85/88 with 1 false green against 59/88 with 29); one fixture app built by the authors, no model in the loop

## History
- 2026-11-18 b152: created from the Reticle repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to own-benchmark-errors-flatter (consolidation): published figure never re-derived after code changes inverted
