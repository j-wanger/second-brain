---
name: Repair only the program with the most common execution result
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Given several sampled programs, drop those that fail the visible tests, then debug only the program whose execution result is most common.

## Sources
- notes/items/arxiv-org-abs-2304-05128.md: Section 2

## History
- 2026-11-16 b49: created from Self-Debugging
