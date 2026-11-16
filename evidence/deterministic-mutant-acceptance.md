---
name: Accept a generated mutant by code checks only
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Accept a model-generated mutant only if its edits stay in allowed files, the patch applies and compiles, and at least one reference fail-to-pass test fails; return rejects with feedback, up to three retries.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation Judge, sec 3.1.4; retry limit 3 in the code

## History
- 2026-11-16 b25: created from SWE-Mutation
