---
name: Ask the test runner what it will collect
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Classify tests by content, such as what they import, not by filename, and ask the test runner which tests it will collect instead of re-implementing its glob matching.

## Sources
- notes/items/gh-ark0n-codeman.md: check-browser-test-excludes; read, not run

## History
- 2026-11-16 b36: created from Codeman
