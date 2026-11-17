---
name: Prove a mined defect existed by running the later fix's tests
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Admit a defect mined from history only if the later fix's tests fail at the earlier change's head, proving the defect existed, and the earlier change's own tests fail at its base and pass at its head.

## Sources
- notes/items/arxiv-org-abs-2611-01181.md: section 3.1 step 3, four rebuilt repo states per pair

## History
- 2026-11-16 b52: created from Foresight-SWE
