---
name: Preview and real run call one selection function
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
One pure function gives every candidate item a decision and a typed reason (binary, secret, user rule, extension, deleted, too large). The preview and the real run both call it, so their selected sets cannot drift apart.

## Sources
- notes/items/gh-alibaba-open-code-review.md: selection.go; added after preview and run computed the set separately and drifted (#782)

## History
- 2026-11-16 b36: created from the ocr repo
