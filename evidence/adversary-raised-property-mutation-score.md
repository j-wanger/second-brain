---
name: An adversary writing wrong passing versions raised mutation score, at higher cost
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 82 functions and 695 mutants, adding an adversary that writes wrong implementations passing the current property tests raised mutation score from 68-72% to 77-78% (RAG alone 1-2 points), at 2-15 times the cost.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: Table 1; validity rests on 20 hand-checked tests per tool; the main and ablation tables disagree in level, and the gain is partly confounded by subset choice

## History
- 2026-11-16 b58: created from PROBE (property-based testing, ACL Findings 2026)
