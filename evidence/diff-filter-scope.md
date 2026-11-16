---
name: Filter findings to the change at a chosen scope
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Filter findings to the change at a scope: added lines, any hunk line, any line of a changed file, or none; keep filtered ones for logging. Added-only hides breakage on untouched lines; type and test failures need a wider scope.

## Sources
- notes/items/gh-reviewdog-reviewdog.md: diff filter in one tool; the limit on added-only mode is the note's inference (a renamed function breaking a caller)
- notes/items/arxiv-org-abs-2501-15134.md: the authors say their function-level review has weak cross-file context, so failures from code outside the change need test selection and CI

## History
- 2026-11-16 b14: created from reviewdog
- 2026-11-16 b32: Sources line added, from BitsAI-CR
