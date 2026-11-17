---
name: A trained localization agent narrowed its tool use to two commands
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: evidence+}
---
After RL training on a bash-only scaffold, a 14B code-localization model narrowed its tool use to rg and sed alone.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: one trained model

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
