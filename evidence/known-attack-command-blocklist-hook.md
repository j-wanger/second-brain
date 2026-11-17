---
name: Block known-dangerous shell patterns in a pre-tool hook
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Run a regex blocklist drawn from known attacks, covering pipe-to-shell, detached spawn, global git config and core.hooksPath, in the agent's pre-tool-use hooks.

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build section 4.3; Claude Code PreToolUse and Cursor hooks; not evaluated

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
