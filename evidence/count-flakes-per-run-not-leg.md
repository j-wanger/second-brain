---
name: Count flake recurrences per run, not per platform leg
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
Deduplicate flake reports by parent job, so one run that fails the same test on two platform legs counts as one event, not two, toward the fix threshold.

## Sources
- notes/items/gh-nodejs-node-pull-65562.md: Node counts unique PRs and unique parent jobs, deduplicating overlapping report windows

## History
- 2026-11-16 b46: created from Node PR 65562
