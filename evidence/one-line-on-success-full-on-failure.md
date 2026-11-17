---
name: A check prints one line on success and everything on failure
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Wrap checks the agent runs so success prints one line and failure prints the full output, keeping passing checks out of context without hiding a failure.

## Sources
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: the root quality command; no measurement

## History
- 2026-11-16 b48: created from HumanLayer's CLAUDE.md post
