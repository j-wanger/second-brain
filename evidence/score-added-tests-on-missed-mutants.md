---
name: Score added tests only on the mutants the existing suite missed
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Score a test suite added to an existing one by relative detection rate: the share of mutants it kills among those the existing suite missed, micro-averaged.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md: SWE-Mutation sec 4.3, Relative Detection Rate

## History
- 2026-11-16 b29: created from the SWE-Mutation final PDF note
