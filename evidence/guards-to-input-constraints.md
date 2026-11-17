---
name: Turn guard clauses into input constraints by code
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
AST analysis finds guard clauses such as raise and assert and maps them back to input constraints, so property-test input generators skip inputs that only hit error handlers.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: PROBE grounding step (section 3.1); not ablated on its own

## History
- 2026-11-16 b58: created from PROBE (property-based testing, ACL Findings 2026)
