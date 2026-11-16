---
name: Leave out lines most tests run incidentally when scoring a test
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Count how many distinct tests execute each line, and behind an explicit threshold drop foundational lines most tests touch, so a test's mutant kill rate measures the code specific to it.

## Sources
- notes/items/arxiv-org-abs-2608-15188.md: foundational_code.py

## History
- 2026-11-16 b26: created from the Claude-authored tests study
