---
name: Match known private values exactly before falling back to patterns
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Seed a redactor with real values from the owner's own data (databases, fixtures, schema annotations, git author and co-author fields) and match them exactly, including JSON-escaped, URL-encoded and NFD forms; regex patterns come second.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: veil's known-value detector and git source; bots and AI co-authors are skipped
- notes/items/blog-gitguardian-com-the-state-of-secrets-sprawl-2026.md: before copy-out of a sandbox holding a live model API key, exact-match the injected key values against every copied-out file and record; no pattern library, no false positives (proposed, not built)

## History
- 2026-11-16 b46: created from veil
- 2026-11-16 b63: Sources line from GitGuardian's 2026 secrets sprawl report
