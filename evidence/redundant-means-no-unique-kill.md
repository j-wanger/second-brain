---
name: A test is redundant only if removing it loses nothing measured
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Call a test redundant only when removing it loses no coverage and no killed mutant, that is, it has no unique kill; measure that with and without the test before deleting it.

## Sources
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: Section III-D definition with JaCoCo coverage and PIT mutation score
- notes/items/gh-se2p-pynguin.md: Pynguin _select_minimal_assertions: greedy set cover over a kill map, prune assertions others cover, drop kill-nothing ones
- notes/items/gh-se2p-pynguin.md: count tests whose kill set sits inside the union of the others' as a redundancy measure (proposed, not run)
- notes/items/stryker-mutator-io-blog-announcing-stryker-js-5-brave-new-dimension.md: count unique kills per test from a full mutant-by-test fail matrix; one zero-unique test can go alone, two at once need a recheck; unique kills say nothing outside the bug set
- notes/items/arxiv-org-abs-2502-06556.md: two tests can run the same lines and check different things, so coverage overlap is not redundancy; with planted bugs the analogue is unique kills (the note's inference)

## History
- 2026-11-16 b11: created from Understanding Test Deletion
- 2026-11-16 b11: Sources line from the coverage-effectiveness study
- 2026-11-16 f-b11: coverage-effectiveness study Sources line removed (verifier b11: the paper does not define test redundancy, and the coverage-selects/kills-judge point is already on measure-checker-on-a-panel)
- 2026-11-16 b28: Sources line added, from Pynguin
- 2026-11-16 b28: Sources line added, second line from Pynguin (redundancy count)
- 2026-11-16 b29: Sources line from the StrykerJS 5 post; statement unchanged
- 2026-11-16 b32: Sources line added, from MultiFileTest
