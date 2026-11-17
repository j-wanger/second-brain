---
status: dropped
dropped_why: "verifier b84, log 12803: duplication, single commits and permission declarations are not review discussion of edits, so it does not support review-instruction-file-edits; no idea covers agent config files left ungoverned or unmaintained (store_gap)"
name: Agent config files are often copied, rarely edited and seldom limit permissions
kind: finding
attached_to:
  - {to: review-instruction-file-edits, as: evidence+}
---
Across 10,008 repos and 6,145 agent config files, 10.1% were cross-repo exact duplicates, 58% had one commit, and 0.5% declared permissions, against 33% of Actions workflows.

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build section 7 corpus study; the parser threw out 16% of raw matches

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
- 2026-11-17 f-b84: dropped (verifier b84, log 12803): the corpus measures duplication, single commits and permission declarations, not review of edits, so it does not support review-instruction-file-edits; no idea covers config files left ungoverned, and lint allows no unattached finding
