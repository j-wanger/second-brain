---
name: A source-scanning test guard fails on unreadable files and counts what it read
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A test guard that scans source files panics on a file it cannot read and returns how many files it visited, so the test can assert the count and an empty scan cannot pass silently.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: tests/common/source_scan.rs

## History
- 2026-11-16 b37: created from worktrunk
