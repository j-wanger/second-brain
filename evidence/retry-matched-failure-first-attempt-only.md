---
name: Retry a matched known failure only on the first attempt
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry a failure that matches a known issue only after the first attempt, because a repeat failure may have another cause and retries cost.

## Sources
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: BuildRetryOnboard.md; the stated reasons

## History
- 2026-11-16 b45: created from dotnet Build Analysis Known Issues
