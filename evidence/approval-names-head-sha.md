---
name: Count an approval only if it names the current head commit
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
On a change with agent-written commits, require a set number of human approvals, count an approval only when it names the current head commit, and flag it stale after a push.

## Sources
- notes/items/gh-anthropics-claude-code-action.md: agent-approval-check counts /approve <head-sha> comments; the claim that the vendor runs it internally is unverified

## History
- 2026-11-16 b20: created from the Claude Code GitHub Action
