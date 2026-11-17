---
name: A collapsed lockfile diff can hide a large dependency change
kind: finding
attached_to:
  - {to: review-only-the-anomalies, as: evidence+}
---
A collapsed lockfile diff let a one-line dependency change pull in about 27,800 lines no reviewer saw, so hiding a file from review is safe only where code checks it.

## Sources
- notes/items/docs-github-com-en-repositories-working-with-files-managing-files-customizing-ho.md: cites Socket.dev; no documented attack abusing the generated-file marker itself was found

## History
- 2026-11-17 b82: created from the GitHub linguist-generated docs study (cited third-party figure)
