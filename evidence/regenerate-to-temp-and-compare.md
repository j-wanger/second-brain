---
name: Regenerate into a temp folder and compare, never writing the tree
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Check generated files by regenerating them into a temporary folder and comparing with the tree, never writing the source tree; also fail on a file that claims to be generated but that no generator produced.

## Sources
- notes/items/matklad-github-io-2022-03-26-self-modifying-code-html.md: Go's TestGeneratedFilesUpToDate in the ssa compiler package

## History
- 2026-11-16 b39: created from matklad's self-modifying code post
