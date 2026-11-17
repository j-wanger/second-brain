---
name: Match known private values exactly before falling back to patterns
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Seed a redactor with real values from the owner's own data (databases, fixtures, schema annotations, git author and co-author fields) and match them exactly, including JSON-escaped, URL-encoded and NFD forms; regex patterns come second.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: veil's known-value detector and git source; bots and AI co-authors are skipped

## History
- 2026-11-16 b46: created from veil
