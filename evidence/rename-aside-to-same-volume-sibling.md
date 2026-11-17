---
name: Rename aside to a sibling on the same volume, not the temp folder
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When renaming a tree aside before deleting it, use a sibling path on the same volume: a rename across volumes fails with EXDEV and quietly falls back to the slow in-place delete.

## Sources
- notes/items/gh-microsoft-vscode-blob-main-src-vs-base-node-pfs-ts.md: VS Code's default target is under os.tmpdir(); its atomic-delete caller passes a sibling path; the EXDEV fallback on Windows runners is inferred from runner layout, not verified

## History
- 2026-11-17 b77: created from VS Code's pfs.rimraf note
