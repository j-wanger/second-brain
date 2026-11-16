---
name: Extra spend bought little accuracy; failing runs did not stop
aliases: [cost-accuracy curve flattens]
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Ranking a task's four runs by cost, accuracy rose from the cheapest to the second cheapest, then flattened; costly runs repeated views and edits of one file. Models spent more on tasks they failed, because they did not stop.

## Sources
- notes/items/arxiv-org-abs-2604-22750.md: Sections 3 and 4; the model ranking by tokens held on the 230 tasks all models solve and the 100 all fail; repeated-file counts come from precomputed columns, labelling unverified
- notes/items/arxiv-org-abs-2607-03691.md: in a harness-evolution study, failed tasks used about 2.7 times the tokens of resolved ones

## History
- 2026-11-16 b9: created from the agent token consumption paper
- 2026-11-16 b10: Sources line from the harness-evolution study
