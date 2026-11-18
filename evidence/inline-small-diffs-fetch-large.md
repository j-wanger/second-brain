---
name: Inline a small diff for the reviewer; let it fetch a large one
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Inline the diff in a reviewer's prompt only when the change touches at most 2 files and at most 256 KB; otherwise give a short summary and have the reviewer collect the diff with read-only git commands.

## Sources
- notes/items/gh-openai-codex-plugin-cc.md: codex-plugin-cc collectReviewContext in scripts/lib/git.mjs (unmeasured)
- sources/repos/openai__codex-plugin-cc.md: plugins/codex/scripts/lib/git.mjs: DEFAULT_INLINE_DIFF_MAX_FILES = 2, DEFAULT_INLINE_DIFF_MAX_BYTES = 256 * 1024; untracked files over 24 KB are skipped with a note (unmeasured)

## History
- 2026-11-16 b62: created, from the codex-plugin-cc repo
- 2026-11-18 b146: Sources line from the codex-plugin-cc repo study
