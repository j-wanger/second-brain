---
name: A pure move commit shows only exact renames
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
When an agent is asked only to move files, check its commit with git's rename detection: every row must be a 100% rename or an import-line edit; any other change is an out-of-scope edit.

## Sources
- notes/items/arxiv-org-abs-2411-04444.md: proposed by the note after an unrequested edit in a refactoring; untested

## History
- 2026-11-16 b64: created from Liu et al.'s LLM refactoring study
