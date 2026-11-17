---
name: Statement-level changed-code coverage separated flakes better than class-level
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
With hybrid statement and class coverage of the changed code, 90% of known flaky tests' runs touched no change, 11 points better than class-level coverage.

## Sources
- notes/items/doi-org-10-1145-3180155-3180164.md: DeFlaker, Table 4; Java projects

## History
- 2026-11-16 b64: created from the DeFlaker study note
