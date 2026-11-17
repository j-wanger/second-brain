---
name: A skill-smell judge's weighted F1 hid low recall on single smells
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
A model judge for 21 skill smells reached weighted F1 of 0.79 and 0.61 for two models over 5 seeds, weighted over yes and no; per-smell "yes" recall fell as low as 0.29.

## Sources
- notes/items/arxiv-org-abs-2607-01456.md: RQ3 benchmark JSONs in the replication package; the paper HTML drops the F1 numbers

## History
- 2026-11-16 b59: created from the SKILL.md smells paper
