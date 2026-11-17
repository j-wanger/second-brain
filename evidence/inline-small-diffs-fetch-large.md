---
name: Inline a small diff for the reviewer; let it fetch a large one
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Inline the diff in a reviewer's prompt only when the change touches at most 2 files and at most 256 KB; otherwise give a short summary and have the reviewer collect the diff with read-only git commands.

## Sources
- notes/items/gh-openai-codex-plugin-cc.md: codex-plugin-cc collectReviewContext in scripts/lib/git.mjs (unmeasured)

## History
- 2026-11-16 b62: created, from the codex-plugin-cc repo
