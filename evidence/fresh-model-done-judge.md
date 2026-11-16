---
name: A fresh model judges a done condition held outside the conversation
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Decide completion with a fresh model rather than the one doing the work, after each turn, against a done condition the harness holds outside the conversation, so the condition survives resume and compaction.

## Sources
- notes/items/code-claude-com-docs-en-goal.md: /goal installs a session-scoped prompt Stop hook; a small fast model judges; unmeasured

## History
- 2026-11-16 b34: created from the /goal docs
