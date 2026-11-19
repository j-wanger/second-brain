---
name: Each judge tier barely agreed with the constructed pair labels
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Inside a three-tier judge cascade, agreement with constructed regression labels was Cohen's kappa 0.13 for the cheapest tier (n=512), -0.06 for the middle (n=209) and -0.04 for the strongest (n=111); about half of missed pairs had identical outputs.

## Sources
- sources/repos/lloydjf__ratchet.md: bench/results/2026-10-16/report.md and ADR 0024; construction labels, not human ones, and the authors call the pair labels noisy

## History
- 2026-11-18 b138: created from the Ratchet repo study; the label noise, not only the judges, may explain the low agreement
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): judge tiers scored on labelled right and wrong regression pairs agreed near chance, a checker measured on both sides
