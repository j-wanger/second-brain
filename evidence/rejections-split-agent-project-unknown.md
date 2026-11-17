---
name: Only about a third of rejected agent PRs were the agent's fault
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Hand-labelling 353 rejected agent PRs found 35.7% agentic failure, 31.2% non-agentic causes and 33.1% unknown, so a rejection label alone misattributes about two-thirds of outcomes.

## Sources
- notes/items/arxiv-org-abs-2605-22534.md: MSR '26, two annotators, kappa about 0.90 on a calibration subset only; some labels visibly noisy; of 110 non-agentic closures, 54 were for inactivity and about 22 pointed to a duplicate or superseding PR (the note's tally)

## History
- 2026-11-16 b66: created from the agent-PR merge and rejection study
