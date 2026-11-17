---
name: Redact every request field by default, and block on a redaction error
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
  - {to: guard-fails-closed, as: technique}
---
Redact every string in every request field except a few config keys, rather than a list of known fields, and fail the request when redaction errors. One agent CLI sent the home directory in an undocumented field.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: veil's proxy; a redaction error returns 502

## History
- 2026-11-16 b46: created from veil
