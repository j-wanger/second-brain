---
name: Agent PRs rarely weakened checks, merged or closed
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
In 98 held-out merged PRs touching tests, blind labels found unexplained check weakening in 0/42 agent PRs and 3/56 human ones, and rewritten expectations in 4/42 and 10/56. Closed unmerged agent PRs showed 2/62.

## Sources
- sources/repos/MykytaStel__repopilot.md: tests/integrity/REPORT.md; one model labeler that also wrote the detectors, exploratory, search-ranked sample; maintainer review lowered human 3/56 to 2/56 and closed 2/62 to 1/62

## History
- 2026-11-17 b99: created from the RepoPilot repo study
