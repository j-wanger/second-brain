---
name: Agent-to-agent starts limited to an allowlist declared in code
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Starting another agent is itself a recorded action, allowed only for agent names a code-declared allowlist gives the current run; any other name is refused with a tool error listing the allowed names.

## Sources
- sources/repos/mozilla__bugbug.md: hackbot_runtime/actions/agents.py raises a ToolError naming the allowed agents; unmeasured

## History
- 2026-11-18 b143: created from the bugbug repo study
