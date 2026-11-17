---
name: A smaller reviewer model led on F1 by making more findings
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
On 150 review samples, Haiku 4.5 beat Sonnet 4.6 on F1 (0.365 against 0.343) by making 186 findings against 135, with lower precision (0.486 against 0.558); Sonnet won severity-weighted F1 (0.543 against 0.485).

## Sources
- notes/items/arxiv-org-abs-2606-15689.md: one vendor's bake-off, diff-only review without tools, one run, no significance tests; the lead is 12 extra true positives

## History
- 2026-11-17 b82: created from the LLM code review bake-off (arXiv 2606.15689)
