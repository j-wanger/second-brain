---
name: Write a large artifact to a file and return its path
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Save a screenshot to the caller's path when one is given; otherwise one of 2_000_000 bytes or more goes to a temporary file and only its path is returned, while smaller ones are attached inline.

## Sources
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: src/tools/screenshot.ts

## History
- 2026-11-17 b90: created from the chrome-devtools-mcp repo
- 2026-11-17 b115: Sources line from the pi-skills repo study; statement unchanged
- 2026-11-17 f-b115: pi-skills Sources line removed (verifier b115: the source writes every screenshot to a file with no size threshold, so it does not support the size rule); moved to keep-loaded-context-small
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): per-call tool output returned as a path when large
