---
name: Lineage-weighted self-improvement beat DGM and SICA at a fixed eval budget
kind: finding
attached_to:
  - {to: weight-parents-by-descendants, as: evidence+}
---
With 800 evaluations, lineage-weighted search reached 56.7% on SWE-bench Verified-60 in 517 hours, against DGM 53.3% in 1231 hours and SICA 50.0%; Polyglot 30.5% vs 27.1% vs 25.4%. Single runs, no intervals, possible benchmark overfitting.

## Sources
- notes/items/arxiv-org-abs-2510-21614.md: HGM Table 2, about $5,000 total
- notes/items/gh-metauto-ai-hgm.md: HGM repo study: also Polyglot 347 against 2385 hours; gains are a few tasks on a 60-task subset with no seeds or error bars, so the hour savings are the stronger claim

## History
- 2026-11-16 b62: created, from the Huxley-Godel Machine paper
