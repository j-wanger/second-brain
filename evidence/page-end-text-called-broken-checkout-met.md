---
name: "A drive that stopped when the page showed the goal's end text called a broken checkout met"
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A model-driven drive stopped as goal met when the page showed the goal's quoted end text, skipping the check on its own writes; on a broken checkout the page said charged $133.60 while the order went out at full price.

## Sources
- sources/repos/reticlehq__reticle.md: CHANGELOG; one broken-checkout case; the model's finish verdict, which runs the check on writes, now decides and the step budget bounds it (the case to avoid)

## History
- 2026-11-23 b180: created from the Reticle repo study (removal lens, note item 50)
