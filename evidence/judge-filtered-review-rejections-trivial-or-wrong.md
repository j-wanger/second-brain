---
name: Rejected generated review comments were mostly trivial or incorrect despite a judge filter
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
At Mozilla, 35% of rejected generated review comments were trivial and 33% incorrect, even though a fresh-context LLM judge had filtered them; how much the filter removed was never measured.

## Sources
- notes/items/arxiv-org-abs-2411-07091.md: RevMate: rejection reasons after the fresh-context LLM filter

## History
- 2026-11-16 b62: created, from the RevMate user study; a model checker that let wrong work through
