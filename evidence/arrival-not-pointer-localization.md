---
name: Count a file as found only when the agent arrived at it
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Score localization from the trace, counting a file only when the agent arrived at it; a path that appeared only in a search result list counts as a pointer, not an arrival.

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: scoring/localization.py View B, the canonical and stricter view for the authors' own arm
- sources/repos/TransformerOptimus__supercoder-eval.md: the README argues an engine's ranked list is a pointer, not the agent reaching a file, and reports both views; unmeasured

## History
- 2026-11-16 b17: created from Code Isn't Memory
- 2026-11-17 b106: Sources line from the SuperCoder eval repo; statement unchanged
