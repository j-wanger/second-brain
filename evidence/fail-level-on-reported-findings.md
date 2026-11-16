---
name: "One named severity threshold decides blocking, over reported findings only"
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Decide a check's exit with one named severity threshold (none, any, info, warning, error) compared only against the findings it reported after filtering to the change.

## Sources
- notes/items/gh-reviewdog-reviewdog.md: exit-code logic in one tool; read, not run

## History
- 2026-11-16 b14: created from reviewdog
