---
name: Tag generated paths so git itself can collapse or select them
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
---
A host's generated-file marker collapses only its web view, not git output. Tag generated paths with one attribute macro that also sets a binary diff driver, and select or drop them in git commands by attribute pathspec.

## Sources
- notes/items/docs-github-com-en-repositories-working-with-files-managing-files-customizing-ho.md: CPython's [attr]generated macro; the note checked locally (git 2.50, gh 2.91) that linguist-generated changes nothing in git diff, git merge or gh pr diff, and that the pathspec works

## History
- 2026-11-17 b82: created from the GitHub linguist-generated docs study
