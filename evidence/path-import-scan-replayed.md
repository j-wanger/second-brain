---
name: A two-rule scan for a recurring platform bug caught every past case
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A two-regex static check for raw-path imports, replayed on the pre-fix commits of four lost rounds, flagged all 5 lines the fixes changed; on the current tree it gave 3 hits, all in frozen archives, none in live code.

## Sources
- notes/items/gh-nodejs-node-issues-31710.md: the note author's replay in one repo; the rules were written for the shapes that failed

## History
- 2026-11-16 b46: created from Node issue 31710
