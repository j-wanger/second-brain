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
- notes/items/arxiv-org-abs-2509-09853.md: SWE-Effi: unresolved attempts cost 2-5x more than resolved ones (8.9M vs 1.9M tokens, 658 s vs 167 s for one setup); single runs on 50 issues
- notes/items/arxiv-org-abs-2610-22732.md: TokenEconomizer Sec. 2: on 60 coding tasks, failed runs were 17% of tasks but 32% of spend
- sources/repos/LongjuBai__agent_token_consumption_analysis.md: the paper's analysis repo; README only, no numbers
- sources/repos/centre-for-software-excellence__SWE-Effi.md: blog

## History
- 2026-11-16 b9: created from the agent token consumption paper
- 2026-11-16 b10: Sources line from the harness-evolution study
- 2026-11-16 b16: Sources line from SWE-Effi; statement unchanged
- 2026-11-16 f-b30: Sources line from TokenEconomizer, merged from failed-runs-overspend (verifier b30, log 3926); statement unchanged
- 2026-11-17 b98: Sources line from the paper's analysis repo
- 2026-11-17 b118: Sources line from the SWE-Effi repo; statement unchanged
