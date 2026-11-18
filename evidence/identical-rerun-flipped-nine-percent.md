---
name: An identical rerun flipped about 9% of task outcomes
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Rerunning one arm with the same prompts resolved 25 vs 23 of 70 tasks, with outcomes differing on 6 of 70, about 9%.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: one rerun pair, a later day, an undated model alias, so provider drift mixes with sampling noise
- sources/repos/integrallis__act-context.md: paper/main.tex: byte-identical protocol at temperature 0; the API exposes no dated snapshot or seed

## History
- 2026-11-16 b18: created from the act-context study
- 2026-11-17 b132: Sources line added from the act-context repository note
