---
name: Agent refactorings mostly sit in commits that do not say so
kind: finding
attached_to:
  - {to: keep-refactors-apart-from-fixes, as: evidence+}
---
In 14,998 agent Java commits, 26.1% stated refactoring intent, and 36.6% of refactoring instances sat in commits with no refactoring wording, so agent refactorings were tangled with other changes.

## Sources
- notes/items/arxiv-org-abs-2511-04824.md: v2, sections 4-5; mostly Codex (89.3%); intent is a broad keyword regex over the message

## History
- 2026-11-17 b82: created from the agentic refactoring study (arXiv 2511.04824 v2)
