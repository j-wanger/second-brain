---
id: evaluation/5
theme: evaluation
question: When can the gold answers, scoring instrument and run record be trusted?
principle: 'Trust a score only from an instrument checked before scoring: independent gold answers, registered runs and invariant-tested grading code, with each outcome kept with its harness and model version.'
check: 'Inspect the gold-answer provenance records, the run registry, stored outcomes and grader tests. PASS: every gold answer was recorded before the scored run from a source that is not output of any compared system, with a cutoff, snapshot or immutable ID when live and reported agreement where people labelled; every scored run has a registry entry dated before it ran; failed, skipped and timed-out runs are kept with harness and model version; an automated invariant check (graded fraction, replay reproduces recorded results, record authorship) runs at each scoring; compared conditions share one judge version; and each excluded run has a recorded instrument-fault reason. PARTIAL: provenance and registry exist but some live answers are unpinned or human labels lack agreement, invariants run by hand or not at all, environment faults are not separated, or exclusions lack reasons. GAP: gold answers were written after the run or taken from a compared system''s output, runs are not registered
  in advance, or failed runs are dropped.'
status: proposed
ideas:
- label-independent-of-compared-systems
- planted-ground-truth
- pin-live-answers-in-time
- measure-labeller-agreement
- preregister-runs-keep-failures
- check-the-scoring-instrument
- record-harness-version
- separate-environment-faults
- compare-within-one-judge
loose: []
audit: open
---
**Default:** Trust a score only from an instrument checked before scoring: independent gold answers, registered runs and invariant-tested grading code, with each outcome kept with its harness and model version. Take each gold answer from a source independent of every compared system, pin live-source answers to a date or snapshot, plant known items matched by ID where exact scoring is needed, and report agreement where several people label an overlapping sample. Register runs before they run, count skips, timeouts and infrastructure failures, and report environment faults apart from agent faults. Check grading, logging and replay code with invariants at each scoring; compare only within one harness, model version and fixed judge, re-score a headline gain under a second judge, and confirm an anomaly is an instrument fault before excluding it.
**Why:** Labels drawn from one compared system's output can favour it, and grading code can fail silently yet print a plausible number; one audit found most agent benchmarks it checked invalid on outcome validity. Dropping invalid runs reversed one study's advice, and one model scored differently in agent mode and one-shot.
**Changes when:** The claim is precision on real cases: add sampled real runs, since planted items do not carry it; a rule with no false alarms on planted controls held for only about half its flags on real runs.

## Open
- Checker: The check does not test 're-score a headline gain under a second judge' or 'plant known items matched by ID where exact scoring is needed'. PASS checks only that conditions share one judge version.
- Checker: The check is not concrete pass/fail. PASS does not require environment faults reported apart from agent faults, but PARTIAL lists 'environment faults are not separated', so a system that meets every P
- Checker: The ALL entry in r6-input.json still carries the old 31-word principle ('fixed and checked ... every outcome kept beside'). Update it to the rewritten 29-word one.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
