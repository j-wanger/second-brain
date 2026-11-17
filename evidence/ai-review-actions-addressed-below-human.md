---
name: AI review actions' comments were addressed far less than humans'
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Across 5,652 review comments on merged pull requests, 60% of human comments were valid and addressed, against 19.2% for the best AI review action and 0.9% for the worst; hunk-level tools scored 6.5-19.2%, file-level 0.9-4.2%.

## Sources
- notes/items/arxiv-org-abs-2508-18771.md: 16 GitHub Marketplace review actions, 2023-2024, diff-only with no repo access or tests; one tool wrote 534 of the 689 hunk-level comments; humans aim 79% of comments at newcomers

## History
- 2026-11-17 b82: created from the AI code review GitHub Actions study (arXiv 2508.18771)
