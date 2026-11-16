---
name: A second filter model traded reviewer recall for precision
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Adding a filter model over an LLM reviewer's comments moved offline precision and recall from 57.0/45.5 to 65.6/39.8.

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR ReviewFilter, offline; judged by the system's own base model

## History
- 2026-11-16 b32: created from BitsAI-CR
