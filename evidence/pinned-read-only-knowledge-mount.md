---
name: "Mount an arm's knowledge read-only and check the bare arm sees none"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Mount the knowledge an arm receives as a digest-pinned, Markdown-only, symlink-free read-only tree; check that the no-knowledge arm exposes none, and reject a submitted patch that changes the delivered docs.

## Sources
- sources/repos/SYSUSELab__RepoNorm.md: runner/task_knowledge.py and task_documents.py (unmeasured)

## History
- 2026-11-17 b104: created from the RepoNorm repo study
