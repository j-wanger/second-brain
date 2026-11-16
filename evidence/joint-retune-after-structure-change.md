---
name: Re-tune all prompts together after choosing the structure
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
After picking a multi-agent topology, run one more joint prompt optimization over all its agents, so each prompt fits the neighbours it will run with.

## Sources
- notes/items/arxiv-org-abs-2502-02533.md: MASS stage 3; added 0.8 points in the stage ablation (77.6 to 78.4)

## History
- 2026-11-16 b29: created from MASS
