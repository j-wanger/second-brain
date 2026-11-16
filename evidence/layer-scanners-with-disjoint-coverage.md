---
name: Layer scanners whose coverage does not overlap
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Do not rely on one detection tool: pair a server-side scanner for provider tokens with a local scanner for exact literals, so each covers what the other cannot.

## Sources
- notes/items/arxiv-org-abs-2307-00714.md: the note's reading of the paper's advice not to rely on one tool (unmeasured)

## History
- 2026-11-16 b12: created from the secret-detection tools study
