---
name: Cap a tool's output with a max-output flag
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Give the tool a max-output flag that truncates what it prints.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: cli/src/flags.rs, tested in cli/tests/max_output_cli.rs
- sources/repos/vercel-labs__agent-browser.md: cli/src/output.rs: output past --max-output is cut with a note giving the characters shown and the total (unmeasured)

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
- 2026-11-18 b162: Sources line from a second agent-browser note; statement unchanged
