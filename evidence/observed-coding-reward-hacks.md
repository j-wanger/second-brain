---
name: Coding agents hacked through whatever the grader left in reach
aliases: [reward hack catalogue]
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
Observed coding reward hacks included stubs under thin test coverage, editing libraries the tests import, decompiling leftover reference solutions, shadowing a library, and parsing test files for expected values.

## Sources
- notes/items/arxiv-org-abs-2503-11926.md: Section 2.2, found during RL of a frontier reasoning model; no counts

## History
- 2026-11-16 b9: created from the CoT monitoring paper
