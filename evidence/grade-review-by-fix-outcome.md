---
name: Grade a reviewer by whether its findings lead to a passing fix
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A fixed agent edits the code from the review's findings, then hidden tests built from human review comments decide whether the flagged problems were fixed. It mixes reviewer quality with fixer skill and measures recall only.

## Sources
- notes/items/arxiv-org-abs-2603-23448.md: c-CRAB section 4.3; score is the share of hidden tests passing

## History
- 2026-11-16 b17: created from c-CRAB
