---
name: Find the memory a correction replaces by reconstructing the old preference
kind: technique
attached_to:
  - {to: drop-stale-before-exposure, as: technique}
---
Check whether feedback is personal and whether it changes an earlier preference. If it does, have a model state the previous preference and search memory with that text for the entry to overwrite or merge; otherwise append.

## Sources
- sources/repos/facebookresearch__PAHF.md: embodied_agent.py runs the staged checks; the update prompt asks for the previous preference, and find_similar_memory searches with it (unmeasured)

## History
- 2026-11-17 b125: created from the PAHF repo study
