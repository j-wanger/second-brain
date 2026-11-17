---
name: A known-failure pattern lives in an open tracking issue
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Store each known CI failure's match pattern in a labelled tracking issue; only open issues match, so closing the issue retires the pattern. A new or edited pattern back-scans the last 24 hours, then every later failure.

## Sources
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: KnownIssues.md; the issue holds ErrorMessage or ErrorPattern JSON

## History
- 2026-11-16 b45: created from dotnet Build Analysis Known Issues
