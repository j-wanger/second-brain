---
name: Give the verifier the authority to end the run
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
The builder cannot declare the work done; a separate reviewer must agree before the run ends, with an iteration cap.

## Sources
- notes/items/arxiv-org-abs-2503-13657.md: MAST interventions, cyclic topology where only the reviewer-approved lead may end the run
- sources/repos/anthropics__single-agent-loop-kit.md: reference_loop/loop.py feeds the optional verifier's complaint back once; an answer rejected twice is withheld and the run ends as verify_failed

## History
- 2026-11-16 b50: created from MAST
- 2026-11-17 b114: Sources line from the single-agent-loop-kit repo
