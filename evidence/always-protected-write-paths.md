---
name: Hard-code write targets an agent may never change
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Deny writes to a fixed list of files that steer later runs (shell startup files, git config and hooks, editor and agent config, agent command folders), lowercase paths before comparing, and deny unlink so renames cannot get around it.

## Sources
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: sandbox-runtime's always-protected list; lowercasing defeats case tricks on macOS; read, not run
- notes/items/gh-anthropics-sandbox-runtime.md: README Mandatory Deny Paths; blocked even inside allowed write roots
- notes/items/openai-com-index-building-codex-windows-sandbox.md: Codex on Windows denies writes to .git, .codex and .agents by ACL inside the writable workspace; no lowercasing or unlink rule stated
- sources/repos/anthropics__sandbox-runtime.md: sandbox-utils.ts lists dangerous files and directories (shell rc, git hooks and config, IDE folders, .claude/commands, .claude/agents) denied for writes as code-execution or exfiltration paths

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
- 2026-11-16 b20: Sources line from sandbox-runtime
- 2026-11-16 b25: Sources line from the Codex Windows sandbox post
- 2026-11-17 b114: Sources line from the sandbox-runtime repo study
