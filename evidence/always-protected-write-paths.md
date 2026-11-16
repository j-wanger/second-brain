---
name: Hard-code write targets an agent may never change
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Deny writes to a fixed list of files that steer later runs (shell startup files, git config and hooks, editor and agent config, agent command folders), lowercase paths before comparing, and deny unlink so renames cannot get around it.

## Sources
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: sandbox-runtime's always-protected list; lowercasing defeats case tricks on macOS; read, not run

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
