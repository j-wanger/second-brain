---
name: Deny the rival's read until the intended skill is read
aliases: [skill conflict guard]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A pre-tool hook matches reads of skill files against a hand-kept list of conflicting pairs and denies the rival while the intended skill is unread. Models followed the redirect in 96% of 179 denials; exclusive fidelity rose 9.1 points.

## Sources
- notes/items/arxiv-org-abs-2610-11647.md: guard.py, a Claude Code PreToolUse hook of about 50 lines

## History
- 2026-11-16 b5: created from One Skill Too Many
- 2026-11-19 b169: moved from keep-loaded-context-small to enforce-advice-at-action-points (consolidation): hook check at the read action point that sends the agent back
