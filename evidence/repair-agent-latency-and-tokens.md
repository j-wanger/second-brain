---
name: "A repair agent often took longer than developers waited, at high token cost"
kind: finding
attached_to:
  - {to: deliver-before-the-human-acts, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
A production test-repair agent took 9.85 minutes at p50 and 25.83 at p90, against developers' next edit at 6.72 minutes p25; runs averaged 424,149 tokens, about 22.5 million per applied change.

## Sources
- notes/items/arxiv-org-abs-2610-07289.md: proprietary fine-tuned model; per-applied figure is the note's arithmetic

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper
