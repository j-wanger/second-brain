---
name: A larger model as view or edit helper added little
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
Using GPT-5 rather than GPT-5-mini as the viewer or editor helper added little, so a narrow helper job can run on a small model.

## Sources
- notes/items/arxiv-org-abs-2604-26102.md: SWE-Edit appendix E.3 and E.4

## History
- 2026-11-16 b51: created from SWE-Edit
- 2026-11-16 f-b51: dropped (verifier b51, log 7687): match-compute-to-difficulty is about choosing samples, search or revision per task by difficulty; no idea covers sizing the model per helper role (store_gap)
- 2026-11-16 f-fix-b55: restored and attached to the new small-model-for-narrow-helpers (verifier fix-b55, log 8953): a drop with a 'no idea covers' store_gap should have been new
