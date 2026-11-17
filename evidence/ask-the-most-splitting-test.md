---
name: Ask about the generated test that splits candidates most evenly
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
Run every generated test on every sampled program and rank tests by min(pass, fail) / max(pass, fail) over surviving programs; ask about the top test, since it prunes many candidates whatever the answer.

## Sources
- notes/items/arxiv-org-abs-2404-10100.md: Sec. IV-B2, test_ranking.py

## History
- 2026-11-16 b49: created from TiCoder
