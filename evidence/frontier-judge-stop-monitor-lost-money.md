---
name: Frontier judges ranked failing runs better but lost money as stop monitors
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
As early-stop monitors, frontier model judges ranked failures better (Claude Opus 5 AUC 0.747) but raised cost per retained solve: 34.7% for Opus 5 and 116.8% for GPT-5.6 Sol.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: offline replay on SWE-bench Verified
- sources/repos/TIGER-AI-Lab__StopLoss.md: the project homepage: Opus 5 checks cost 44.9% of the execution budget while avoiding 16.0%, so cost per solve rises 34.7%; Claude Sonnet 4.6 executor, 425 runs

## History
- 2026-11-16 b67: created from StopLoss
- 2026-11-17 b106: Sources line from the StopLoss repo; statement unchanged
