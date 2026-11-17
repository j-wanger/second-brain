---
status: dropped
dropped_why: "verifier b82, logs 12460 and 12461: an adoption census neither supports nor limits enforce-advice-at-action-points"
name: Most configured repos steer agents with text files; few register hooks
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Context files appeared in 4,463 of 4,738 repos that configure a coding agent, hooks in 101 and MCP in 124. Of 2,525 Claude repos, 95 (3.8%) register hooks; only 6 of 195 hook entries are model-judged.

## Sources
- notes/items/arxiv-org-abs-2605-08435.md: configuration dataset, Figure 2 (March 2026 snapshot, public repos only); the hook counts are the note's own from 308 committed settings files, kinds by keyword

## History
- 2026-11-17 b82: created from the coding-agent configuration dataset (arXiv 2605.08435); an adoption count, not an effect
- 2026-11-17 f-b82: dropped (verifier b82, logs 12460 and 12461: an adoption census neither supports nor limits enforce-advice-at-action-points)
