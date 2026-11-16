---
name: A deletion skill on a smaller model removed a supported path
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Running a deletion skill, a smaller model deleted a supported legacy path in 2 of 3 runs on one case, and an early pilot used 63% more tokens.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: docs/0.3.4.md; one case and an early pilot

## History
- 2026-11-16 b37: created from deslop
