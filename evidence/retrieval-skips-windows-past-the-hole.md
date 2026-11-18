---
name: Keep the answer out of the retrieval index for a completion task
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
When retrieving repository code to complete a hole, drop every window from the same file that does not end before the hole's context starts, so the ground truth cannot reach the retrieved context.

## Sources
- sources/repos/microsoft__CodeT.md: RepoCoder search_code.py, Jaccard similarity over 20-line windows with stride 2 (unmeasured)

## History
- 2026-11-18 b140: created from the CodeT/RepoCoder repo study
