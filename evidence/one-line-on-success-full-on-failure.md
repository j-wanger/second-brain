---
name: A check prints one line on success and everything on failure
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Wrap checks the agent runs so success prints one line and failure prints the full output, keeping passing checks out of context without hiding a failure.

## Sources
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: the root quality command; no measurement
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice keeps a larger window on a non-zero exit; the note states the habit as show more on failure, less on success (unmeasured)

## History
- 2026-11-16 b48: created from HumanLayer's CLAUDE.md post
- 2026-11-17 b83: Sources line added from tokenjuice
