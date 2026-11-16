---
name: Generate mutants by named strategy groups
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Generate mutants in one round per group (API contracts, boundaries, data shape, state and sequence, expectation detail) and require the model to explain each mutation.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation sec 3.1.3; the note judges expectation-detail mutants (changed error text) to reward brittle exact-match assertions
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md: final PDF, Appendix A; one strategy per mutant

## History
- 2026-11-16 b25: created from SWE-Mutation
- 2026-11-16 b29: Sources line from the SWE-Mutation final PDF note; statement unchanged
