---
name: Load a nested instruction file when the agent reads beneath it
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When the read tool opens a file, append the instruction files between its directory and the project root to the tool output, unless already in the system prompt or loaded by an unpruned read.

## Sources
- sources/repos/kenneth-ge__opencode-context-engineering.md: instruction.ts and read.ts; unmeasured

## History
- 2026-11-18 b135: created from the opencode-context-engineering repo study
