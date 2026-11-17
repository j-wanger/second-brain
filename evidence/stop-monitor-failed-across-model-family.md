---
name: A stop monitor trained on one model family did nothing on another
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
A failure monitor that cut cost per retained solve on GPT runs changed cost +0.2% and caught 0% of failures on Claude Sonnet 4.6 runs of the same benchmark.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: Table 1, SWE-bench Verified, offline replay

## History
- 2026-11-16 b67: created from StopLoss
