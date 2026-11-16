---
name: Filter findings to the change at a chosen scope
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Filter findings to the change at a scope: added lines, any hunk line, any line of a changed file, or none; keep filtered ones for logging. Added-only hides breakage on untouched lines; type and test failures need a wider scope.

## Sources
- notes/items/gh-reviewdog-reviewdog.md: diff filter in one tool; the limit on added-only mode is the note's inference (a renamed function breaking a caller)

## History
- 2026-11-16 b14: created from reviewdog
- 2026-11-16 b32: Sources line added, from BitsAI-CR
- 2026-11-16 f-b32: BitsAI-CR Sources line removed (verifier b32, log 4285): a reviewer's weak cross-file context is an input-context limit, not filtering findings to a diff scope
