---
name: A hook counter that outlived its run let review be skipped silently
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
In a stop-hook review loop, a retry counter not keyed to the run outlived cancellation, so the next loop failed open on its first miss and skipped review silently.

## Sources
- notes/items/gh-hamelsmu-claude-review-loop.md: open PR #14; one reported bug

## History
- 2026-11-17 b82: created from the claude-review-loop repo study
