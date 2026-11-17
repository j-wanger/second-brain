---
name: Have the model vote several times per item and reconcile the votes in code
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
At review and enrichment stages, ask the model 3-5 times per item and reconcile the votes with plain logic rather than another model call.

## Sources
- notes/items/arxiv-org-abs-2507-16459.md: stages/review.py and stages/enrich.py
- sources/repos/AgentToolkit__toolguard.md: review keeps an item only if over half of 5 votes say relevant and checkable; enrich resolves a tied trigger to the pre-call check and may only keep or drop references

## History
- 2026-11-16 b41: created from the ToolGuard paper
- 2026-11-17 b86: Sources line from the ToolGuard repo note
