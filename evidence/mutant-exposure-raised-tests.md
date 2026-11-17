---
name: Developers shown surviving mutants in review wrote more and better tests
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Exposure to surviving mutants in review tracked test hunks written (Spearman 0.9; -0.24 with coverage only), and survival of new mutants fell as exposure rose (Spearman -0.50). Median test hunks added in review: 1 with mutants, 0 without.

## Sources
- notes/items/arxiv-org-abs-2103-07189.md: Google, 662,584 changes, coverage-only control; not randomized, one company, human learning over years; three confounders tested and rejected

## History
- 2026-11-17 b78: created from Google's mutation testing in code review study (ICSE 2021)
