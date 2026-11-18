---
name: Barring test runs barely moved coding agents' resolve rates
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence-}
---
Barring test execution changed resolve rates little: Claude Code 63 vs 64 and 64 vs 67, Codex 74 vs 73 and 73 vs 75. None was significant, but formal equivalence held in only one of six cells.

## Sources
- notes/items/arxiv-org-abs-2606-26978.md: To Run or Not to Run, RQ2; 100 instances per cell, single-issue Python fixes; the Claude Code gap was always negative, and not significant is not no effect
- conflicts with: test-feedback-after-edit-raised-repair
- conflicts with: compliant-runs-lost-more-without-tests
- sources/repos/mathieu0905__To_Run_Or_Not_To_Run.md: artifact OVERVIEW.md, mean gain 1.2 points

## History
- 2026-11-16 b51: created from To Run or Not to Run
- 2026-11-18 f-b139: verifier b139 (log 19108): compliant-subset gaps moved off the artifact Sources line into their own finding, compliant-runs-lost-more-without-tests, marked as conflicting
