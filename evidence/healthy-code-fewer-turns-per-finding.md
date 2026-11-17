---
name: Unhealthy code cost more turns for the same findings
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
About 85% of tokens went to review; unhealthy code brought more turns, not more comments, so cost per finding was 30-42% lower on healthy code.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: exploratory analysis (Sec. 4.6)

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
