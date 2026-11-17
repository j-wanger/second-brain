---
name: Earn each flaky mark with counted evidence, scoped to its platforms
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Before marking a test flaky, post counted evidence on its tracking issue: the window, the counting unit (unique PRs, deduplicated jobs), main-branch runs only, platforms, failure text and report links; mark it only on those platforms, linking that comment.

## Sources
- notes/items/gh-nodejs-node-pull-65562.md: Node PR 65562's four evidence comments and per-platform marks; an agent assisted the triage

## History
- 2026-11-16 b46: created from Node PR 65562
