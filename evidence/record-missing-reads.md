---
name: Record a test's reads of missing files too
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
When recording which files a test depends on, also record attempted reads of files that do not exist, with a sentinel hash, so creating such a file later selects the test.

## Sources
- notes/items/doi-org-10-1145-2771783-2771784.md: Ekstazi hashes a missing file to a sentinel value

## History
- 2026-11-16 b35: created from the Ekstazi paper
