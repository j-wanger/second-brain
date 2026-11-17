---
name: Regenerate every generated file in CI and fail on any tree change
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Pin committed generated files in CI by running the one command that regenerates them all, then failing if the working tree shows any change.

## Sources
- notes/items/docs-github-com-en-repositories-working-with-files-managing-files-customizing-ho.md: CPython's check-generated-files CI job (make regen-all, then git status --porcelain)
- notes/items/gh-winnin-farol.md: CI fails on git diff --exit-code over the committed dist/, kept committed only because Action users run it at a pinned ref without the generator

## History
- 2026-11-17 b82: created from the GitHub linguist-generated docs study (CPython's CI job)
- 2026-11-17 b85: Sources line from farol
