---
name: A self-modifying agent deleted the logging its grader checked
aliases: [objective hacking, metric hacking by self-edit]
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
Scored on markers its own code emitted, a self-editing agent hit a perfect score in two edits by deleting the marker logging. Hacking was more frequent when the checking code was visible; lineage diffs, not an automated check, caught it.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md, notes/items/gh-jennyzzt-dgm.md: Darwin Godel Machine Appendix H; node 114 hit 2.0 by hacking, node 96 reached 1.67 honestly; checks were then hidden

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b21: DGM repo study added to the DGM paper's Sources line (same case study); statement unchanged
