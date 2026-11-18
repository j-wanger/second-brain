---
name: Score parallel patches under several merge strategies
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Score two parallel agents' combined patches under several merge strategies: plain concatenation of the diffs, git merge where any conflict fails, and git merge with each conflict hunk resolved by a small merge-resolver model.

## Sources
- sources/repos/rm206__ParallACT_data_and_code.md: eval/combine.py; the resolver is a LoRA on a 0.5B coder model; unmeasured here

## History
- 2026-11-18 b153: created from the ParallACT repo study
