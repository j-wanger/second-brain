---
name: Preview every computed diff before a mass change touches anything
kind: technique
attached_to:
  - {to: completeness-query-before-work, as: technique}
---
Compute every diff without touching any code host, read a surprising preview as a wrong selection query, then roll out in draft waves, one changeset per repo or directory.

## Sources
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Batch Changes preview with published false, then a draft first wave

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post
