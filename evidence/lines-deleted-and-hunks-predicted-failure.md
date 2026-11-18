---
name: Lines deleted and hunk spread were the strongest failure predictors
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence-}
---
In a model predicting agent success from static task features, the top SHAP features were the gold fix's lines deleted, hunk count and mean gap between hunks, all pushing toward failure; the first issue-text feature ranked 16th.

## Sources
- notes/items/arxiv-org-abs-2608-18280.md: section 4, single agent, Python only

## History
- 2026-11-17 b79: created from the issue-resolution difficulty paper; edit size and spread did carry difficulty here
- 2026-11-17 b122: Sources line from the diffmodel-esem replication package note
- 2026-11-17 f-b122: verifier b122 (log 17000): diffmodel replication-package Sources line removed; the paper note's line already backs this SHAP ranking from the same study
