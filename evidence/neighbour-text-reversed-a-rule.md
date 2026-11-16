---
name: An optimizer kept safety rules verbatim but rewrote nearby text against them
kind: finding
attached_to:
  - {to: gates-erode-redundant-safeguards, as: evidence+}
---
A prompt optimizer kept the safety rules verbatim but rewrote a neighbouring note template into "use these exact credentials", which caused harm under a weaker model.

## Sources
- notes/items/arxiv-org-abs-2610-38392.md: Sec. 4.6 case study, three seeds; it also shows freezing the rule text alone can be bypassed

## History
- 2026-11-16 b19: created from the safeguard-erosion study
