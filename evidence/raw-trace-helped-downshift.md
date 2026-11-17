---
name: A weaker model taking over did better with the raw trace
kind: finding
attached_to:
  - {to: share-full-traces-between-agents, as: evidence+}
---
On downshift to a weaker model mid-run, the raw trajectory beat dropping it: Claude 65.6% against 60.9%, GPT 81.0% against 75.4%. The best handoff level flipped with the direction of the switch.

## Sources
- notes/items/arxiv-org-abs-2608-24358.md: Table 1; one episode per config, hard-task cells small

## History
- 2026-11-16 b59: created from The Handoff Tax
