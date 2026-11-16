---
name: Without a library of adopted harnesses, per-task refinement hurt
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
Removing the library of adopted harnesses, scoping or composition each cost 1.5 to 3.7 points, and per-task refinement with no library lowered one code benchmark from 73.4 to 63.2.

## Sources
- notes/items/arxiv-org-abs-2610-14224.md: ablations, Section 3.2; three runs, no significance tests

## History
- 2026-11-16 b30: created from Harness^2
- 2026-11-16 f-b30: detached from self-correction-needs-external-signal (verifier b30, log 3911): both arms run without a verifier, so the regression comes from missing memory, not missing outside signal
