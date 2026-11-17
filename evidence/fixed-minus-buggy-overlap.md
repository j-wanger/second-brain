---
name: Score overlap with the fixed code minus overlap with the buggy code
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
For a reproduction probe, subtract the output's overlap with the buggy code from its overlap with the fixed code; a positive value suggests the model recalls the fixed version rather than echoing what it was shown.

## Sources
- notes/items/arxiv-org-abs-2506-12286.md: delta-5; negative on newer issues for nearly all models, read by the authors as unseen patches not reproduced

## History
- 2026-11-16 b67: created from The SWE-Bench Illusion
