---
name: A general coding agent scored below a property-test pipeline at far higher cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On a property-test benchmark, Claude Code with Sonnet 4.5 scored 70.79% mutation score for $53.57, below a dedicated adversarial pipeline's 77-78%, which cost $6.07 with DeepSeek.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: Table 1; validity rests on 20 hand-checked tests per tool

## History
- 2026-11-16 b58: created from PROBE (property-based testing, ACL Findings 2026)
