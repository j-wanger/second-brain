---
name: Restricted subagents get no tool to launch a fuller child
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Cap subagent nesting at depth 2, and give the launch tool only to full-capability agent types, so a restricted type cannot escape its tool list by launching a general-purpose child; memory workers also get no messaging tool.

## Sources
- sources/repos/letta-ai__letta-code.md: src/agent/subagents/subagent-depth.ts (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study; spawn-depth-cap-in-control-plane caps depth and concurrency, this one withholds the launch tool by type
