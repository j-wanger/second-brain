---
name: The harm of stacking prompt blocks shrank with model scale and vanished on a stronger model
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
The gap by which a block subset beat the full prompt stack was 32% at 8B, 19% at 70B (p = 0.13) and about 0% on Haiku, where all configurations fell within F1 0.395 to 0.398.

## Sources
- notes/items/arxiv-org-abs-2605-05716.md: sections 5.2 and 7.3; the paper reports the Haiku numbers inconsistently; coding tasks untested

## History
- 2026-11-17 b80: created from the prompt-component factorial study
