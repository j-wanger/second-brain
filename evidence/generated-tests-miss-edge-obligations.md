---
name: Generated tests met boolean boundaries but rarely null, empty or negative ones
kind: finding
attached_to:
  - {to: behaviour-coverage-against-intent, as: evidence+}
---
On 895 complex Java methods, model-generated tests met boolean boundaries about 93% of the time but null 34.8%, empty 38.8% and negative 23.8%; catch blocks scored 0.100 and switch defaults 0.312 on control-flow adequacy.

## Sources
- notes/items/arxiv-org-abs-2610-32548.md: section 6; obligations derived from source by rules; 29.3% of call arguments unresolved statically; gaps held across four models and four strategies

## History
- 2026-11-16 b56: created from ObligBench
