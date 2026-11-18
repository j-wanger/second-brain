---
name: Reject a context edit that grows context past its limit
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
A deterministic gate rejects any model edit of its context that grows it past the limit, or that grows it at all in shrink mode.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: context_env/edit_gate.py
- sources/repos/facebookresearch__context-language-models.md: edit_gate.py fit and shrink gates; a rejected edit is not applied and the model gets a fixed note to replace stale text with a shorter summary

## History
- 2026-11-16 b30: created from Context Language Models
- 2026-11-17 b125: Sources line added from the Context Language Models repo study
