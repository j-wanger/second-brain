---
name: Remove an ablated element from history too, then probe for it
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
  - {to: bound-eval-sandbox-by-information, as: technique}
---
When an arm ablates a context element, remove it from version-control history as well as the working tree, or never commit it, and probe after the run that the agent could not find it.

## Sources
- notes/items/arxiv-org-abs-2601-20404.md: the note's fix for the AGENTS.md study's leaky no-file arm; proposed, not built

## History
- 2026-11-16 b67: created from the AGENTS.md efficiency paper
