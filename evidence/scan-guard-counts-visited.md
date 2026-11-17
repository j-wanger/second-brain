---
name: A source-scanning test guard fails on unreadable files and counts what it read
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A test guard that scans source files panics on a file it cannot read and returns how many files it visited, so the test can assert the count and an empty scan cannot pass silently.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: tests/common/source_scan.rs
- notes/items/gh-gitleaks-gitleaks-issues-2129.md: the count scanned is the only signal that separates clean from read nothing, so report it and fail a scan that read zero

## History
- 2026-11-16 b37: created from worktrunk
- 2026-11-16 b45: Sources line from the gitleaks issue 2129 study
