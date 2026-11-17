---
name: Refuse a report whose diff edits the agent's rule files unasked
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Reject an agent's finished report when its diff touches its own rule files, such as AGENTS.md or CLAUDE.md, unless the task asked for that change.

## Sources
- notes/items/arxiv-org-abs-2607-20759.md: the note's proposal for a report checker, after the config-poisoning attack; unbuilt

## History
- 2026-11-17 b76: created from IssueTrojanBench
