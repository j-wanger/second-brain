---
name: Do not advertise tools whose feature is off
kind: technique
attached_to:
  - {to: consolidate-tools-by-task, as: technique}
---
Withhold from the advertised tool list any tool whose feature is off or unconfigured, rather than advertise it and answer that it is not set up, since its description still steers the agent.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/servers/mcp-tool-visibility.ts; work-state tool descriptions ask the agent to use them as its to-do list (unmeasured)
- sources/repos/tintinweb__pi-subagents.md: with worktree isolation turned off, the isolation parameter and its usage prose are dropped from the tool schema, since leftover prose taught the model to pass the undeclared parameter; replaced asking the model not to request one (the case to avoid, unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
- 2026-11-23 f-b180: verifier b180: Sources line from the tintinweb pi-subagents repo study (note item 17), moved from hide-unusable-choices-from-model; a parameter, not a whole tool, withheld for the same reason; statement unchanged
