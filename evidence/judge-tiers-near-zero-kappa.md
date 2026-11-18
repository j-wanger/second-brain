---
name: Each judge tier barely agreed with the constructed pair labels
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Inside a three-tier judge cascade, agreement with constructed regression labels was Cohen's kappa 0.13 for the cheapest tier (n=512), -0.06 for the middle (n=209) and -0.04 for the strongest (n=111); about half of missed pairs had identical outputs.

## Sources
- sources/repos/lloydjf__ratchet.md: bench/results/2026-10-16/report.md and ADR 0024; construction labels, not human ones, and the authors call the pair labels noisy

## History
- 2026-11-18 b138: created from the Ratchet repo study; the label noise, not only the judges, may explain the low agreement
