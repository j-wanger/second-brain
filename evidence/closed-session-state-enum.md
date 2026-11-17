---
name: Session status is one closed set read through one reader, with blocked reserved for needs-a-human
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Expose each agent session's state as one closed set (working, blocked, done, failed, stopped) through one supported reader; blocked means only that a person is needed, and a finished turn reads done, never blocked.

## Sources
- notes/items/code-claude-com-docs-en-agent-view.md: the state files on disk are declared unstable; only the JSON command is supported

## History
- 2026-11-16 b43: created from the Claude Code agent view docs
