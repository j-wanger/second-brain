---
name: A fix on one platform moved the flake to another
kind: finding
attached_to:
  - {to: pass-on-one-platform-not-another, as: evidence+}
---
A fix for a test flaking on macOS replaced the macOS flaky mark with a Windows one under a new issue, removed 12 days later: the fix moved the failure rather than removing it.

## Sources
- notes/items/gh-nodejs-node-pull-65562.md: commit ebef774a34 and issue 66056; one case

## History
- 2026-11-16 b46: created from Node PR 65562
