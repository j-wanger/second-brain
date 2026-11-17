---
name: A merge-then-loop test generator won at about four times the tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A merged zero-shot phase alone beat CoverUp (87.6% branch, 68.2% mutation); the full pipeline reached 99.9% and 98.6% but used about 6.1M tokens per file against CoverUp's 1.6M, 4.1M of it in the mutation phase.

## Sources
- notes/items/arxiv-org-abs-2610-14808.md: Sect. 5; no comparison at equal tokens

## History
- 2026-11-16 b56: created from Testuary
