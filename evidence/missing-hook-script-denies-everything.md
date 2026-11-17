---
name: A hook that fails open on errors denied every call when its script went missing
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
  - {to: guard-fails-closed, as: evidence-}
---
A rule hook exits 0 on every path, so its errors fail open; yet a missing script exits 2 and denies every tool call in every running session, so failing closed on a broken guard halts all work.

## Sources
- notes/items/gh-anthropics-claude-plugins-official-tree-main-plugins-hookify.md: plugins issue #6095; not reproduced by the note

## History
- 2026-11-16 b66: created from the hookify repo study; attached both ways: the fail-open path supports the idea, the session-wide deny shows the cost of a guard that blocks on its own breakage
