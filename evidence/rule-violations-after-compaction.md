---
name: Rule violations clustered after compaction; the model restated rules it broke
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In one user's sessions, rule violations clustered right after compaction and after off-topic turns, communication rules regressed more than procedural ones, and the model could restate a rule and break it in one session.

## Sources
- notes/items/gh-anthropics-claude-code-issues-89733.md: reported patterns from one user, with rules re-injected from disk after compaction

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; a rule present in context was still broken
