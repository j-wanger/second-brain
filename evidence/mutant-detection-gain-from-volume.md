---
name: A mutant generator's detection gain came with more calls, not better mutants
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A chunked mutant generator raised real-bug detection to 92.61% against 57.86% for a baseline, but per-mutant coupling barely moved (54.94% against 53.12% and 52.23%) while calls per method rose 4.6x.

## Sources
- notes/items/arxiv-org-abs-2603-24560.md: Sec 5 and 6.1; Java only; tokens per query rose from 716 to 979; the note infers much of the gain is mutant volume

## History
- 2026-11-16 b67: created from SMART
