---
name: Show a file with its long function bodies elided
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give the agent a viewer that prints a source file with every function or method body of 5 or more lines elided, so it sees the file's structure without its full content.

## Sources
- sources/repos/SWE-agent__SWE-agent.md: tools/filemap, parsed with tree-sitter (unmeasured)

## History
- 2026-11-17 b104: created from the SWE-agent repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): a viewer tool whose output is shaped for the agent
