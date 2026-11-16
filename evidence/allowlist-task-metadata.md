---
name: Pass the agent only an allowlist of task metadata
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Give the agent only allowlisted task fields (problem statement, requirements, interface) and replace the instance ID with an anonymized one, so metadata such as a target SHA or repo name cannot point to the answer.

## Sources
- notes/items/arxiv-org-abs-2609-08149.md: prepare_evaluation; the anonymized ID is a 32-bit hash of a public ID, so reversible (the note's inference); a salted random ID or none is safer

## History
- 2026-11-16 b18: created from SWE-Bench Pro Verified
