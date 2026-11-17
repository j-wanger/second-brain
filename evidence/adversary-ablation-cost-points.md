---
name: Removing the adversary cost 7.5-11.6% mutation score
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In an ablation of a property-test pipeline, removing the adversary that writes wrong passing implementations cost 7.5-11.6% mutation score; the full system scored 82-84% on that function subset.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: Table 4; a different function subset from the main table, whose full-system score is 77-78%

## History
- 2026-11-16 b58: created from PROBE (property-based testing, ACL Findings 2026)
