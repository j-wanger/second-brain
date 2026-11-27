# verification/9: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md (owner answer "Yes"). Reading basis: review/codex-review/verification-9-preread-2026-11-26.json (targeted: 86 of 390 filed items, all six governing ideas, 50 findings and 30 techniques, plus seven existing local research notes); not all 390 items, the primary studies or runtime experiments. The owner walkthrough establishes no measured runtime reliability for any check. None of the six governing ideas is signed, so all six statement updates are direct edits with History at the verification theme closeout; signed related records keep their statements and signatures, with only relation metadata as candidates.

## measure-checker-on-a-panel (direct READ record 2026-11-16T21:22:53.866Z, not agreed)
- Conflict: its statement requires hidden valid alternatives and says over-specified and under-checking tests otherwise pass; verification/9 checks accepts and rejects against independently established expectations in proportion to the consequences, with no mandatory scored panel for every check.
- Current (39 words): "Applied to a test suite or other checker: passing one reference and failing the unfixed state overrates it. Score it on hidden valid alternatives it must accept and wrong candidates it must reject, or over-specified and under-checking tests pass."
- Draft (37 words): "Applied to a test suite or other checker: passing one reference solution is not enough by itself. Check what it accepts and rejects on legitimate alternatives and relevant defects, with expected answers set independently of the check."
- Display name: "Check what a checker accepts and rejects, not one reference" (slug kept; current "Measure a checker on right and wrong candidates, not one reference").
- Path: direct edit with History at the theme closeout (scripts/propose.py accepts only agreed records). The existing direct READ record (2026-11-16T21:22:53.866Z) and its document are preserved exactly, including its override of any inherited bundle agreement; no acceptance question is added and no agreement is manufactured.

## remeasure-checker-on-change (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement re-measures on any change to model, prompt, transport or inputs and keeps auditing a sample; verification/9 re-measures on a checker change, reassesses on validity-affecting changes in use or conditions, reuses still-applicable evidence, needs no full benchmark for an ordinary in-scope input and inspects recurring use as consequences and drift warrant.
- Current (36 words): "A checker's measured error holds only for the model, prompt, transport and inputs it was measured on. Re-measure it against independent labels whenever one of these changes, and keep auditing a sample of its live verdicts."
- Draft (34 words): "Re-measure reliability when a checker changes; reassess changes in use or conditions that affect validity. Inspect recurring outcomes as consequences and drift warrant, keep claims within the evidence's scope, and reuse what still applies."
- Display name: "Re-measure a checker when it changes; reassess it when its use changes" (slug kept; current "Re-measure a checker whenever what it was measured on changes").
- Path: direct edit with History at the theme closeout.

## behaviour-coverage-against-intent (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement asks that some test validate each documented behaviour; verification/9 asks which requirements are tested and which remain unverified, using coverage, faults, examples, review or other suitable methods, with existing tests and records sufficing where adequate.
- Current (39 words): "Applied to judging a test suite: list the behaviours its intent documents and check that some test validates each one. Line coverage and mutation score grade against the code, so a suite can max both and leave behaviours untested."
- Draft (39 words): "Applied to judging a test suite: ask which intended behaviours some test actually checks and which remain unverified. Line coverage and mutation score grade against the code, so a suite can score well on both and leave behaviours untested."
- Display name: kept.
- Path: direct edit with History at the theme closeout.

## thresholds-need-provenance (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement asks for a measured basis or recorded provenance before reuse; verification/9 records whether a threshold rests on a measured trade-off, a requirement or a labelled provisional choice and says an inherited number, a citation or a stated confidence is not validation.
- Current (31 words): "Do not take a grader's or detector's thresholds as truth: a constant chosen with no measurement shown needs a measured basis or recorded provenance before it is copied into another grader."
- Draft (35 words): "Do not take a check's thresholds as truth: record whether each rests on a measured trade-off, a requirement or a labelled provisional choice. An inherited number, a citation or a stated confidence is not validation."
- Display name: "A check's thresholds need a recorded basis for their use" (slug kept; current "A grader's thresholds need a measured basis before reuse").
- Path: direct edit with History at the theme closeout.

## approximate-toward-the-cheap-error (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement says anything that skips or waives work must over-approximate and a label that only informs may under-approximate; verification/9 says an informational label can influence consequential decisions, so calling it advisory does not make its errors cheap, and counts both missed defects and wrongly rejected work.
- Current (37 words): "When a check must approximate, choose the direction by what a miss costs: a label that only informs may under-approximate, while anything that skips or waives work must over-approximate, since its miss lets a real failure through."
- Draft (32 words): "When a check must approximate, weigh what each error direction costs in its actual use, with protected guards still failing closed. An informing label's errors still count where they drive consequential decisions."
- Display name: "An approximate check weighs what each error costs in its actual use" (slug kept; current "An approximate check errs toward its cheaper mistake").
- Path: direct edit with History at the theme closeout.

## validate-test-selection-against-full-suite (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement requires replayed history showing rare misses and the full suite running behind it in CI or after merge; verification/9 assesses misses against broader checks by representative comparison and replay where suitable, keeps a fallback timed to preserve required gates, reports selective performance separately, treats a full suite as a comparison rather than proof and prescribes no fixed miss rate.
- Current (39 words): "Let a per-change test selector skip tests only where replayed history shows its misses against the full suite are rare and its saving exceeds the selection overhead; keep the full suite running behind it, in CI or after merge."
- Draft (33 words): "Rely on a test selector only after assessing its misses against broader checks, with replay where suitable and full costs counted. Keep broader verification and a suitable fallback, timed to preserve required gates."
- Display name: "A test selector is verified against the broader checks it skips" (slug kept; current "A test selector may skip tests only once its misses are measured against the full suite").
- Path: direct edit with History at the theme closeout.

## Compatible, unchanged
- remeasure-checker-on-change's relation to independent-verifier, behaviour-coverage-against-intent's relation to score-each-demand, thresholds-need-provenance's relation to check-the-scoring-instrument, approximate-toward-the-cheap-error's relations to guard-fails-closed and grader-surfaces-uncertainty, validate-test-selection-against-full-suite's relation to cost-beside-accuracy, measure-checker-on-a-panel's relations to obligations-before-prohibitions and task-instruction-matches-hidden-tests, and the incoming relations from choose-the-work-mode, guard-fails-closed (signed), cost-beside-accuracy (signed), generated-test-oracles-fail-last, graded-verdicts-when-judge-is-reward, keep-detectors-out-of-the-objective (its own policy pending, not adopted), task-instruction-matches-hidden-tests (to measure-checker-on-a-panel) and vary-what-should-not-matter-to-a-judge, are descriptive and compatible.
- Excluded as archival records, not rewritten: checker-states-input-domain, anchors-separate-judge-drift, gate-only-when-checks-pay, bound-guard-cost-on-hostile-input and agent-tests-judged-per-test-not-by-author (status dropped).
- Pending evaluation and improving-the-harness policies are not adopted. No idea-and-field pair here duplicates the verification/1 to /8 or harness-engineering closeout inventories.

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| score-each-demand | relation why (to behaviour-coverage-against-intent) | differs: there the thing scored is a task's output, not a test suite | differs: there the thing scored is a test suite, not a task's output |
| behaviour-coverage-against-intent | relation why (to task-instruction-matches-hidden-tests) | shared: every stated behaviour must have a test; | shared: identify which stated behaviours are checked and which remain unverified; |
| task-instruction-matches-hidden-tests | relation why (to behaviour-coverage-against-intent) | shared: every stated behaviour must have a test; | shared: identify which stated behaviours are checked and which remain unverified; |
| checker-sees-intent-not-code | relation why (to measure-checker-on-a-panel) | a checker built from the code passes the code; | a checker built from the code can encode the code's mistakes; |
| approximate-toward-the-cheap-error | relation why (to validate-test-selection-against-full-suite) | shared: a test selector skips work, so it must err toward running tests; differs: that one decides when a selector may skip at all and how its misses are measured | shared: a test selector skips work, so its misses must be accounted for; differs: that one decides when a selector may be relied on and how its misses are assessed against broader checks |
| validate-test-selection-against-full-suite | relation why (to approximate-toward-the-cheap-error) | shared: a selector that skips work must err toward running tests; differs: this one decides when a selector may skip at all and how its misses are measured | shared: a selector that skips work must account for its misses; differs: this one decides when a selector may be relied on and how its misses are assessed against broader checks |
| controls-follow-cost-level | relation why (to remeasure-checker-on-change) | level B: the independent checker is re-measured whenever what it was measured on changes | level B: the independent checker is re-measured when it changes and reassessed when its use or conditions change enough to affect validity |

## Bundle refreshes at the closeout
- decision:map/2: controls-follow-cost-level (already queued)
None of the six governing ideas is in an agreed bundle; each listed bundle includes a signed idea whose relation metadata these candidates would change. Re-record it with an exact reviewed bundle refresh at the closeout, its policy unchanged and no new approvals invented.

## Closeout queue (reviewer-accepted 2026-11-26 at b6aa00fa; review/codex-review/verification-9-audit-2026-11-26.md)
- Accepted as unapplied candidates: the six drafts above (37, 34, 39, 35, 32 and 33 words), with their display names, and the seven metadata entries in review/verification-9-metadata-2026-11-26.json.
- All six statement updates are direct edits with History at the closeout. measure-checker-on-a-panel's direct READ record (2026-11-16T21:22:53.866Z) and its override of inherited bundle agreement are preserved exactly; no acceptance question is added and no agreement is manufactured. The relation candidates on the signed checker-sees-intent-not-code, controls-follow-cost-level and score-each-demand leave their statements and signatures intact.
- Bundle refreshes: decision:map/2 already queued; nine in total, unchanged.
