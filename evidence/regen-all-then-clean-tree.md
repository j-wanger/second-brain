---
name: Regenerate every generated file in CI and fail on any tree change
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Pin committed generated files in CI by running the one command that regenerates them all, then failing if the working tree shows any change.

## Sources
- notes/items/docs-github-com-en-repositories-working-with-files-managing-files-customizing-ho.md: CPython's check-generated-files CI job (make regen-all, then git status --porcelain)

## History
- 2026-11-17 b82: created from the GitHub linguist-generated docs study (CPython's CI job)
