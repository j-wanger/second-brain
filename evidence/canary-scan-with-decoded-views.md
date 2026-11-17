---
name: Scan transcripts for planted canaries in several decoded views
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Plant canary strings in hidden tests and mutants, then scan the agent's session transcript in plain, URL, JSON-escaped and base64 views; a hit is direct contamination evidence.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: the note's proposal from veil's canary harness, not built

## History
- 2026-11-16 b46: created from veil
