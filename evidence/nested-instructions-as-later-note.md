---
name: Deliver nested instruction files as a later note, not in the system prompt
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Load instruction files below the working directory only when a file tool works under one, and give them to the agent as a note at the next request, so the system prompt stays byte for byte as it began.

## Sources
- sources/repos/skeeto__prospero.md: src/instructions.cpp; root-to-cwd files are capped at 64 KiB, and a repository's imports must lie inside the project with symlinks resolved; unmeasured

## History
- 2026-11-18 b156: created from the Prospero repo study
