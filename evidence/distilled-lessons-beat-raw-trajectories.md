---
name: Distilled lessons raised a coding agent where raw-trajectory memory barely moved
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
  - {to: raw-value-summary-key, as: evidence-}
---
On SWE-bench Verified, distilled lesson memory raised one model from 34.2% to 38.8% and another from 54.0% to 57.4%; memory of raw trajectories moved them +1.2 and -0.6. One run per cell, memory built on the test tasks.

## Sources
- notes/items/arxiv-org-abs-2509-25140.md: ReasoningBank Table 3; test-time learning setting, no held-out split, no variance
- conflicts with: distilled-lessons-below-no-memory

## History
- 2026-11-16 b50: created from ReasoningBank
