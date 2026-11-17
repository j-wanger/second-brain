---
name: Propose properties from related functions in the codebase
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
Build a small graph of nearby functions from imports and classes and look in it for inverse pairs (encode/decode), state invariants (push/pop) and relational identities (stdev = sqrt(variance)) to propose test properties.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: PROBE planning step (section 3.2); not ablated on its own

## History
- 2026-11-16 b58: created from PROBE (property-based testing, ACL Findings 2026)
