---
name: Restore agent config files from a trusted base before the run
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Before the agent starts on an untrusted change, delete the config files the change controls (agent instructions, tool servers, hooks, package config) and check them out from the trusted base, keeping the change's versions as inert data for review.

## Sources
- notes/items/gh-anthropics-claude-code-action.md: src/github/operations/restore-config.ts; links followed only to tracked, unmodified files

## History
- 2026-11-16 b20: created from the Claude Code GitHub Action
