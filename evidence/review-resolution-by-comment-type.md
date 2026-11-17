---
name: Developers resolved design review comments least often
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Of 4,000 LLM reviewer comments in production, a later commit touched the commented line for 43.3% of readability, 41.9% of bug, 36.2% of maintainability and 28.6% of design comments; 39.3% overall.

## Sources
- notes/items/arxiv-org-abs-2510-05450.md: Atlassian, Fig. 5 counts, June and July 2025; no significance tests in the paper; the note's z-tests put design below the others (p < 0.01) and readability level with bugs (p = 0.51); no data released

## History
- 2026-11-17 b82: created from the Atlassian review comment type study (arXiv 2510.05450)
