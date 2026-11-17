---
name: Count work autonomous only when no human added commits
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Split accepted agent work into no feedback loop, agent revised after review, and human committed code, and count it autonomous only when no reviewer or human added commits.

## Sources
- notes/items/arxiv-org-abs-2605-22534.md: the paper's merged-PR labels; the note applies them to its own lanes

## History
- 2026-11-16 b66: created from the agent-PR merge and rejection study
