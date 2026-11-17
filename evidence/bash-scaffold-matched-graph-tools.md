---
name: A plain bash scaffold beat a graph-tool scaffold for localization
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: evidence+}
---
Sonnet 4.5 on a plain bash scaffold reached 82.0 file and 61.8 function F1 in code localization, beating the same model on a scaffold with special graph tools at 79.9 and 43.6.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: no same-setup tool ablation; baselines copied from other papers
- conflicts with: code-index-tools-raised-resolve

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
- 2026-11-16 b58: conflict line added: a same-harness study found code-index tools raised localization
