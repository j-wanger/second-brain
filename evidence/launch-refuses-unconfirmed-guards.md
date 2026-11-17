---
name: Refuse to start a run unless the runtime confirms its guards are applied
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
  - {to: guard-fails-closed, as: technique}
---
After registering guard hooks, refuse to start the run unless the agent runtime reports that the hooks were applied and that their fail-closed mode is supported; otherwise a guard set to fail closed would fail open or never run.

## Sources
- notes/items/gh-anthropics-claude-agent-sdk-python.md: initialize refuses to start without hook_on_failure_supported, or when hooks_applied is false

## History
- 2026-11-16 b67: created from the Claude Agent SDK for Python
