---
name: Store only symptoms a passing re-run proved flaky
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Add a failure symptom to the flaky table only when a re-run passed; a re-run can prove a failure flaky but never prove it real, so a failure that fails again is recorded as failed again, not as real.

## Sources
- notes/items/arxiv-org-abs-2310-06298.md: Section 3.1; the 'failed twice, not not flaky' wording is the note's

## History
- 2026-11-16 b41: created from the SAP HANA flaky-symptom matching paper
