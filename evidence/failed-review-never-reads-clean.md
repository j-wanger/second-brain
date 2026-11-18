---
name: A review that did not happen never reads as a clean review
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
If a review cannot launch, say the work was not reviewed. Write the output the agent reads only on a deliberate handoff: an interrupted review saves to history only, and a load error with no annotations returns an error.

## Sources
- sources/repos/umputun__revdiff.md: plugins/revdiff-planning/scripts/plan-review-hook.py returns ask with "plan not reviewed this round"; app/revdiff/main.go keeps empty output from reading as a clean review

## History
- 2026-11-18 b161: created from the revdiff repo note
