---
name: Squash prior commits to hand over state without history
kind: technique
attached_to:
  - {to: share-full-traces-between-agents, as: technique}
---
To hand a follow-on agent only the file state of earlier work, soft-reset to the base commit and squash all prior commits into one, so git history reveals nothing of its predecessor; keep history for the with-history arm.

## Sources
- sources/repos/rm206__ParallACT_data_and_code.md: workspace.py REPO_ONLY visibility; unmeasured here

## History
- 2026-11-18 b153: created from the ParallACT repo study
