---
name: Prompt variables carry file paths, never file contents
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Fill prompt template variables for context files with absolute paths, never contents, so scope and context files cannot bloat the prompt; the agent reads what it needs. An absent variable gets a none-provided placeholder.

## Sources
- sources/repos/umputun__revmux.md: app/prompt/compose.go; read, not run

## History
- 2026-11-18 b161: created from the revmux repo note
