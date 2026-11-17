---
name: "Name what must be gone and check it, and what may be deleted"
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
For removal work, the task names the exact paths and symbols that must be gone; an end check asserts each is absent and that deleted tests are a subset of an allowed list, catching leftovers and over-deletion.

## Sources
- notes/items/arxiv-org-abs-2607-28887.md: proposed by the note, untested; renaming defeats a text-absence check
- notes/items/arxiv-org-abs-2411-04444.md: proposed by the note: compare requirement markers and test files removed between base and tip with the list the removal brief allows; not built
- notes/items/arxiv-org-abs-2511-04824.md: proposed by the note: at land time, test files a change deletes must appear in the brief's named list; today only prose

## History
- 2026-11-16 b33: created from To Add Is Machine, To Delete Is Human
- 2026-11-16 b64: Sources line from Liu et al.'s LLM refactoring study (note's proposal)
- 2026-11-17 b82: Sources line from the agentic refactoring study
