---
name: Key hook state to the run and keep user text out of parsed files
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Key every counter and state field a hook keeps to the run ID, and keep user text out of any file the hook parses, so stale state or a task line cannot rewrite what the hook reads.

## Sources
- notes/items/gh-hamelsmu-claude-review-loop.md: the note's remedy for PR #14 and for parse_field reading the task text, where a line starting phase: could be rewritten

## History
- 2026-11-17 b82: created from the claude-review-loop repo study
