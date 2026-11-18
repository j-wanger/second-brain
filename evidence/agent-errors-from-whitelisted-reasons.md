---
name: Build a tool's error text for the agent from whitelisted reasons only
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Turn every caught error in a sandboxed tool into a message built only from a whitelisted reason plus the agent's own input, never the raw error message, so no host path can reach the agent by construction.

## Sources
- sources/repos/yamadashy__repomix.md: src/mcp/tools/mcpToolRuntime.ts (unmeasured)

## History
- 2026-11-18 b164: created from the Repomix repo study
