---
name: Each test declares its target paths, so orphans retire by code
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Each test file declares the source paths it tests in a header; an audit script deletes tests whose targets are gone and lists groups of tests with the same targets.

## Sources
- notes/items/gh-nirecom-agents.md: bin/audit-tests.sh

## History
- 2026-11-16 b37: created from nirecom agents
