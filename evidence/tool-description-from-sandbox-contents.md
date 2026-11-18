---
name: "Generate the shell tool's description from what the sandbox holds"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Build the shell tool's description from the sandbox itself: the working directory, the first 8 files plus a count of the rest, binaries found on its PATH, and format-specific tool hints for detected file types.

## Sources
- sources/repos/vercel-labs__bash-tool.md: src/tools/bash.ts and src/tools-prompt.ts (unmeasured)

## History
- 2026-11-18 b162: created from the bash-tool repo study; the description states the real environment rather than a fixed text
