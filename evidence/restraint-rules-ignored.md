---
name: Restraint rules held almost never, whatever the steering
aliases: [refuse and handoff compliance]
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence-}
---
Refuse rules: 0% compliance native for all four agents, 0-10% with the clause quoted, at most 23% after feedback. Handoff: 0% under every condition but one. The strongest model kept its contribution in 30 of 30 corrected cases.

## Sources
- notes/items/arxiv-org-abs-2607-26819.md: RepoComplianceBench Table 1; one run per instance on 25-30 instances per cell (0/30 allows up to 11.6%); simple issues, four agents

## History
- 2026-11-16 b7: created from RepoComplianceBench
