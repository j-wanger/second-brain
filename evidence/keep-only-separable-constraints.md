---
name: "Keep a constraint only if a fix can break it"
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Keep a candidate constraint only if one can describe a patch that fixes the bug yet breaks the constraint, so the demand is scorable apart from task success.

## Sources
- notes/items/arxiv-org-abs-2609-04167.md: seed-selection prompt
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: seed-selection prompt: the constraint comes from the PR review suggestion, and a non-compliant fix must pass the functional test

## History
- 2026-11-16 b42: created from the review-constraint test paper
- 2026-11-17 b91: Sources line added, from the SWE-Gate repository
