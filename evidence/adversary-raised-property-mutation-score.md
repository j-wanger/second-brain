---
name: A property-test pipeline with an adversary raised mutation score, at higher cost
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 82 functions and 695 mutants, a property-test pipeline (grounding, planning, and an adversary writing wrong versions that pass the tests) scored 77-78% mutation score against 68-72% for plain models (RAG alone 1-2 points), at 2-15 times the cost.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: Table 1; validity rests on 20 hand-checked tests per tool; the main and ablation tables disagree in level, and the gain is partly confounded by subset choice

## History
- 2026-11-16 b58: created from PROBE (property-based testing, ACL Findings 2026)
- 2026-11-16 f-b58: gain credited to the whole PROBE pipeline against plain models, not to adding an adversary (verifier b58, log 8803); the adversary's own share is the separate ablation finding
