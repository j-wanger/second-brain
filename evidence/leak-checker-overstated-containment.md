---
name: A leak checker overstated containment until it decoded transforms
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A privacy proxy's first leak checker reported 15 of 20 bypasses contained; once the checker decoded every transform, only 9 were. The authors fixed the checker before the product.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: the project README; the author's own runs, unverified
- sources/repos/lemonadesaltbagel__veil.md: repo study, README.md; after fixes the authors report 21 of 21 transforms contained, calling the matrix evidence, not proof

## History
- 2026-11-16 b46: created from veil
- 2026-11-18 b138: Sources line from the veil repo study; statement unchanged
