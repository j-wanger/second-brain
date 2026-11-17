---
name: Verify a review finding is reachable before giving it a severity
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
First check each review finding: can the program reach that state? Only real ones get high, medium or low, others false or maybe-false; each verdict cites one sentence of evidence; severity ignores rarity, fix cost and pre-existence.

## Sources
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD step-03-triage.md; prompt text only, unmeasured

## History
- 2026-11-16 b45: created from BMAD-METHOD
