---
name: "Replace a hallucinated name with the nearest real one"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
When the model names a file or function that does not exist, replace it with the nearest real name by edit distance so the pipeline does not crash. Silent replacement hides errors that might better be counted.

## Sources
- notes/items/arxiv-org-abs-2502-05368.md: Appendix E localizer

## History
- 2026-11-16 b55: created, from the Otter paper note
