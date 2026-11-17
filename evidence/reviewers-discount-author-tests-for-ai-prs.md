---
name: Surveyed reviewers discounted author tests on AI pull requests
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Of 239 surveyed reviewers, 15.0% would trust AI output because tests pass, against 52.6% trusting a human author's reasoning; for AI pull requests, "tests cover the risky behaviour" as sufficient evidence fell from 41.0% to 23.8%.

## Sources
- notes/items/arxiv-org-abs-2610-21144.md: Sections 4.3.1 and 4.4; stated judgment, not behaviour; human item always asked first; purposive sampling, no attention checks

## History
- 2026-11-16 b65: created from the AI-authored pull request trust survey
- 2026-11-17 f-b65: moved from grade-by-world-evidence to independent-verifier, stated judgment (verifier b65, log 10082): reviewers discount evidence the author produced; passing tests are executed state, so discounting them is not judging by state first
