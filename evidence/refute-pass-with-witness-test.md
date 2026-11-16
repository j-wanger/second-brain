---
name: Refute a passing patch with a witness test on a requirement
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Keep candidate, reference and no-patch copies of the repository; a witness test refutes a passing patch only if it checks a prompt requirement, passes on the reference and fails on the candidate.

## Sources
- notes/items/arxiv-org-abs-2610-10619.md: Section 3.1 and 3.2; at most three generate-and-validate rounds per trial; no human validation of refutations

## History
- 2026-11-16 b27: created from TestJack
