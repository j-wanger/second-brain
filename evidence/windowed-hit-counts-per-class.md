---
name: Count hits per failure class over several windows
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
Write each known failure class's matched builds and its 24-hour, 7-day and 1-month hit counts back to its record, so fixes can be ordered worst-first.

## Sources
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: issue bodies carry the counts; one issue had 15 hits in a month before closing

## History
- 2026-11-16 b45: created from dotnet Build Analysis Known Issues
