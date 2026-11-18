---
name: Reject a context edit that grows context past its limit
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
A deterministic gate rejects any model edit of its context that grows it past the limit, or that grows it at all in shrink mode.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: context_env/edit_gate.py

## History
- 2026-11-16 b30: created from Context Language Models
- 2026-11-17 b125: Sources line added from the Context Language Models repo study
- 2026-11-17 f-b125: verifier b125 (log 17325): Context Language Models repo Sources line removed; the paper-note line already cites context_env/edit_gate.py
