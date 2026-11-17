---
name: Label flakiness from pass and fail in one same-commit group
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Label a test flaky from execution evidence: group results by test, commit and job context; a failure plus a pass in one group is flaky, three or more passes with no failure is observed stable, anything else stays unlabelled.

## Sources
- notes/items/arxiv-org-abs-2607-09345.md: RQ3 mining scripts over GitHub Actions; 86 flaky tests across 26 repos; one annotator found a cause for 42%
- notes/items/gh-rwx-research-captain.md: Captain's Flaky(): at least one pass and one failure among one test's attempts, a pure function of attempt history

## History
- 2026-11-16 b33: created from How Far Are We from Detecting Flaky Tests?
- 2026-11-16 b38: Sources line from Captain
- 2026-11-16 b46: Sources line from action-junit-report
- 2026-11-16 f-b46: action-junit-report Sources line removed (verifier b46, log 6683): it never labels fail-plus-pass as flaky; the any-pass-wins merge is already the case to avoid on record-first-failure-before-retry
