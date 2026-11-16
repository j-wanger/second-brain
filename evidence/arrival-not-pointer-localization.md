---
name: Count a file as found only when the agent arrived at it
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Score localization from the trace, counting a file only when the agent arrived at it; a path that appeared only in a search result list counts as a pointer, not an arrival.

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: scoring/localization.py View B, the canonical and stricter view for the authors' own arm

## History
- 2026-11-16 b17: created from Code Isn't Memory
