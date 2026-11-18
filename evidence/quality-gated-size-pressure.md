---
name: Turn on size pressure only after a quality floor; ship the smallest of the best
kind: technique
attached_to:
  - {to: promote-loosely-select-at-the-end, as: technique}
---
Keep the size penalty at zero until the best quality passes a floor (0.85), then let it grow; deliver the smallest suite among those tied for best quality.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: ucb.py and search.py deliver
- sources/repos/ccsnow127__TeSearch.md: repo ucb.py: a bandit picks the size to request; the penalty strength is max(0, best quality minus H), H 0.85

## History
- 2026-11-16 b56: created from TeSearch
- 2026-11-17 b118: Sources line from the TeSearch repo; statement unchanged
