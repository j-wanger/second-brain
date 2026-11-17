---
name: A calibrated stop threshold killed far more successes on another benchmark
kind: finding
attached_to:
  - {to: spend-before-the-run, as: evidence+}
---
A stop threshold calibrated for a 2-10% false-kill target killed 27.8% of successes on SWE-bench Pro, keeping 72.2%, while cutting cost per solve 24.2%.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: Table 2, GPT-5.6 Luna; offline replay

## History
- 2026-11-16 b67: created from StopLoss
