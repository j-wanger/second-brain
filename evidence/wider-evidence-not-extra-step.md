---
name: The gain came from wider evidence, not the extra analysis step
kind: finding
attached_to:
  - {to: mutation-reads-the-population, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
A parent-only distill step with the same model, budget and format scored 92.0%, the same as the baseline; reading the whole population scored 96.0%.

## Sources
- notes/items/arxiv-org-abs-2610-36660.md: Table 3, one benchmark, one run

## History
- 2026-11-16 b19: created from PCE
