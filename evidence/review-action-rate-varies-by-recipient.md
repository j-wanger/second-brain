---
name: Whether a review comment is acted on varies with trigger and author
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence-}
---
Manually triggered AI reviews were addressed 14.4% against 9.0% for automatic ones (104 manual, p=0.05); authors with 1,000+ prior commits acted on 3.3%, newcomers on 16%; 64% of 50 replies to unaddressed comments defended the code.

## Sources
- notes/items/arxiv-org-abs-2508-18771.md: Sec. IV-C factor model; the authors call these associations, not causes

## History
- 2026-11-17 b82: created from the AI code review GitHub Actions study (arXiv 2508.18771); a limit, since the acted-on rate also measures who reads the finding
