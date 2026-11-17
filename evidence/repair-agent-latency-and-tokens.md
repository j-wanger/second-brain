---
name: "A repair agent's latency sat within developers' own response times, at high token cost"
kind: finding
attached_to:
  - {to: deliver-before-the-human-acts, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
A production test-repair agent took 9.85 minutes at p50 and 25.83 at p90, against developers' next edit at 6.72 minutes p25 and 27.48 p50; runs averaged 424,149 tokens, about 22.5 million per applied change.

## Sources
- notes/items/arxiv-org-abs-2610-07289.md: proprietary fine-tuned model; per-applied figure is the note's arithmetic

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper
- 2026-11-16 f-b42: statement gives both developer percentiles and name drops "often took longer" (verifier b42, log 6005): the developers' p50 of 27.48 minutes is above the agent's 9.85
