---
name: Cap a tool's output with a max-output flag
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give the tool a max-output flag that truncates what it prints.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: cli/src/flags.rs, tested in cli/tests/max_output_cli.rs

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
- 2026-11-18 b162: Sources line from a second agent-browser note; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21468): sources/repos/vercel-labs__agent-browser.md line removed: the item was created in b81 from this repository's --max-output flag; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): a tool parameter capping its output
