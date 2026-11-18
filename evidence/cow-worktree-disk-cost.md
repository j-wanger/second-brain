---
name: "A copy-on-write worktree with untracked files cost far less disk than a plain one"
kind: finding
attached_to:
  - {to: agent-per-working-copy, as: evidence+}
---
On one macOS repository of 153,607 files, a copy-on-write worktree with untracked files took 75 MiB, against 479 MiB for a plain git worktree without them and 27 GiB with them copied.

## Sources
- sources/repos/electric-dragon-80000v__pi-cowboy.md: README table; one repository on APFS, single measurement; ext4 has no copy-on-write and falls back to checkout

## History
- 2026-11-17 b122: created from the pi-cowboy repo note
