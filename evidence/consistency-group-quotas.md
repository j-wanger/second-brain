---
name: Fill subset slots per past-pass-count group by largest remainder
kind: technique
attached_to:
  - {to: subset-stratified-by-past-outcome, as: technique}
---
Group items by their exact pass count over prior runs, then give each group subset slots proportional to its size, rounding by largest remainder. With one prior run the groups are simply pass and fail.

## Sources
- notes/items/arxiv-org-abs-2609-24928.md: selection/groups.py, consistency_groups and proportional_quotas; needs at least one prior run, three or more recommended
- sources/repos/SAILResearch__swe-agent-subset-selection.md: replication package selection code consistency_groups and proportional_quotas

## History
- 2026-11-17 b77: created from the subset selection paper
- 2026-11-17 b103: Sources line from the subset-selection replication package
