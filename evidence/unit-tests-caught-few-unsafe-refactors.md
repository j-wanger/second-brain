---
name: Unit tests caught few unsafe refactorings
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
102 unit tests (59 from the projects, 43 generated) failed on only 4 refactoring solutions, while 22 were unsafe; people inspecting by hand found the rest, so a green suite was weak proof that behaviour was kept.

## Sources
- notes/items/arxiv-org-abs-2411-04444.md: assumes the 4 failures are among the 22 (inferred by the note)

## History
- 2026-11-16 b64: created from Liu et al.'s LLM refactoring study
