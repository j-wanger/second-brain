---
name: A fifth to a third of patches passing a generated test were wrong
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
With no refinement, 50 of 229 Claude patches (21.8%) and 58 of 176 GPT-4o patches (33.0%) that passed an issue-generated test still failed gold or regression tests.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: Table 1; TDD-Bench Verified, 449 Python instances, two older models, one test generator by the same authors

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
