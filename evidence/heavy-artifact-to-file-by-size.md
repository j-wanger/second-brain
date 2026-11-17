---
name: Write a large artifact to a file and return its path
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Save a screenshot to the caller's path when one is given; otherwise one of 2_000_000 bytes or more goes to a temporary file and only its path is returned, while smaller ones are attached inline.

## Sources
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: src/tools/screenshot.ts

## History
- 2026-11-17 b90: created from the chrome-devtools-mcp repo
