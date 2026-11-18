---
name: Strip ambient setup from scripted runs
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Run scripted agent invocations in a bare mode that skips hooks, skills, MCP servers and project instruction files, so the run behaves the same everywhere.

## Sources
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: --bare flag; unmeasured
- sources/repos/max-sixty__worktrunk.md: commit-message subcalls run with --safe-mode (no hooks, plugins, MCP, skills or CLAUDE.md) and no session persistence; unmeasured

## History
- 2026-11-16 b58: created from the Claude Code best practices page
