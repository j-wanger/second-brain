---
name: Squash prior commits to hand over state without history
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
To hand a follow-on agent only the file state of earlier work, soft-reset to the base commit and squash all prior commits into one, so git history reveals nothing of its predecessor; keep history for the with-history arm.

## Sources
- sources/repos/rm206__ParallACT_data_and_code.md: workspace.py REPO_ONLY visibility; unmeasured here

## History
- 2026-11-18 b153: created from the ParallACT repo study
- 2026-11-18 f-b153: verifier b153 (log 20362): squashing history withholds the predecessor's trace, the opposite of passing the full trace, so it cannot carry out share-full-traces-between-agents; moved to bound-eval-sandbox-by-information (decide what the agent may see and enforce it at the workspace), beside rebuild-repo-as-one-commit; statement unchanged
