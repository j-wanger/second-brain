---
name: A leak checker overstated containment until it decoded transforms
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A privacy proxy's first leak checker reported 15 of 20 bypasses contained; once the checker decoded every transform, only 9 were. The authors fixed the checker before the product.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: the project README; the author's own runs, unverified

## History
- 2026-11-16 b46: created from veil
