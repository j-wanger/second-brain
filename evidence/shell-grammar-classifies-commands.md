---
name: "Classify agent shell commands with a shell grammar, not a model"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse each agent shell command with a shell grammar into executables and a skeleton such as 'git && grep | head'; this named 98.86% of calls without a model call.

## Sources
- notes/items/arxiv-org-abs-2606-30560.md: tree-sitter-bash; runtime attributed only to single-executable calls

## History
- 2026-11-16 b42: created from TraceLab
