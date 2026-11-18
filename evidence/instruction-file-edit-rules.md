---
name: Cut an instruction file by deleting first and keeping commands in pointers
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cutting an agent instruction file: delete before rewriting, remove rules a linter or config already enforces, move procedures to skills or nested files, and keep the operative command inline in any pointer; a bare link is worse than a copy.

## Sources
- notes/items/gh-githubnext-gh-cao-issues-1578.md: the curator prompt's edit rules; every edit cites evidence
- sources/repos/perplexityai__SPACE.md: SPACE's root AGENTS.md keeps only repository-wide contracts, sends task procedures to skills or localized files, and forbids restating what validators and CI enforce (unmeasured)

## History
- 2026-11-16 b36: created from the AGENTS.md curator issue
- 2026-11-18 b148: Sources line from the SPACE repo study
