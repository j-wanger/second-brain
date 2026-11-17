---
name: Frontier judges ranked failing runs better but lost money as stop monitors
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
As early-stop monitors, frontier model judges ranked failures better (Claude Opus 5 AUC 0.747) but raised cost per retained solve: 34.7% for Opus 5 and 116.8% for GPT-5.6 Sol.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: offline replay on SWE-bench Verified

## History
- 2026-11-16 b67: created from StopLoss
