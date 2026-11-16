# Planted resolution test, b4 to b6

Before b4 to b6 ran, 13 of the 24 sources were given an expected target in `planted-b4-b6.json`: the existing idea the store should absorb them into. The file stayed outside the repo until the batches ran, so the ingest agents never saw it.

Result: **13 of 13 reached an expected idea**, either as a refine or through an evidence item attached to it. In 4 of the 13, the agent also created an idea:
- `check-the-scoring-instrument`: partial, overlapping grader-surfaces-uncertainty.
- `error-analysis-before-evaluators`: new.
- `hand-notes-hold-what-rarely-changes`: a child of note-what-the-record-lacks, which was an expected target.
- `lethal-trifecta`: partial, overlapping agent-writable-state-is-attack-surface.

The out-of-scope probe was the 2016 Google flaky-tests post. It came back as two findings attached to small-gaps-need-intervals and grader-surfaces-uncertainty, which is one of the outcomes the expectations allowed.

Limits of this test:
- The expectations were written by the orchestrator, not by the owner.
- Several of them allow alternatives ("X or Y"), so they are lenient.
- The test checks that the store absorbs sources. It does not check that the agent adds no rival ideas, which only the verifiers judge.
- 13 sources are too few to report a rate.
