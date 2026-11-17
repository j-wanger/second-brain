---
name: An ablation's deleted context file stayed readable in git
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
In a context-file ablation, the no-file arm deleted AGENTS.md from the working tree but left it in git HEAD in 113 of 113 runs, so the agent could see the deletion and read the file through git.

## Sources
- notes/items/arxiv-org-abs-2601-20404.md: found by the note's author in the replication package's saved diffs; whether any run read it was not checked

## History
- 2026-11-16 b67: created from the AGENTS.md efficiency paper
