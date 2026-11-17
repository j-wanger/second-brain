---
name: A second, structure-blind leak guard over the exact outgoing body
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
After redaction, a second guard scans the exact outgoing body without sharing the redactor's field list, and also checks decoded views: escapes, case, reversal, rot13, hex runs, spaced letters, base64 at every alignment, cut-off heads and tails.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: veil's guard and decode modules (read in code)

## History
- 2026-11-16 b46: created from veil
