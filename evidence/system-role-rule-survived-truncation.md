---
name: "A rule kept in the system role survived truncation"
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: mixed}
---
With the safety rule placed in the system role, hierarchical truncation kept it in every one of 30 scenarios and passed 0.9 of downstream probes, against 0.8667 for type-aware compaction, contradicting the script's stated hypothesis.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: results/instruction_hierarchy_comparison.json; 30 scenarios, one downstream model, single run; discordant pairs 3 vs 4

## History
- 2026-11-18 b154: created from the knowledge-triage repo study; keeping the rule outside what is cut worked as well as classifying it
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as evidence-
- 2026-11-18 x: attached both for and against persist-state-before-context-loss; now one mixed attachment (owner ruling: mixed type)
