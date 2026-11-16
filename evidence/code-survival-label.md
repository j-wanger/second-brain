---
name: Label agent work by how much of its code survives
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Label a unit of agent work by code survival: the share of its added lines still present in the final merged diff, computed from git alone.

## Sources
- notes/items/arxiv-org-abs-2603-03800.md: section 2.3; best real-world critic AUC was 0.69 with the survival label against 0.58 with PR merge
- notes/items/arxiv-org-abs-2604-20779.md: survival is the share of the agent's net lines reaching the commit; coding efficiency also charges the agent's own rewrites

## History
- 2026-11-16 b13: created from the rubric-supervised critic paper
- 2026-11-16 b42: source added from SWE-chat
