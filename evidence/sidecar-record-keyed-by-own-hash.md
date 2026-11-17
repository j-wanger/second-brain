---
name: Store the record outside, keyed by its own hash, with a pointer where it binds
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Keep a large record outside, keyed by a hash of its own bytes, and leave only that short id where the binding is needed, such as in the commit message.

## Sources
- notes/items/docs-datalad-org-en-stable-generated-man-datalad-run-html.md: datalad run sidecar mode, off by default (md5 of the record bytes)

## History
- 2026-11-16 b64: created from the datalad run manual and source
