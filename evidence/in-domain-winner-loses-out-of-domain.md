---
name: In-domain retrieval winners lost out of domain
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
BM25 lost to models trained on one dataset by 7-18 points in-domain but held up out of domain; on one argument-retrieval set BM25 scored 0.367 and every dense model 0.240 or lower.

## Sources
- notes/items/arxiv-org-abs-2104-08663.md: Table 2, Touché-2020; 2021 models

## History
- 2026-11-16 b10: created from BEIR
