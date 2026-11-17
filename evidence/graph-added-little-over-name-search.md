---
name: In a localization agent, name search mattered far more than the code graph
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
In an issue-to-code localization agent's ablation, removing graph traversal cost about 2 points at file level and 5 at function level, while removing name search or the BM25 index cost 11 to 19 points.

## Sources
- notes/items/gh-gersteinlab-locagent.md: LocAgent paper Table 6 as read by the repo note; fine-tuned Qwen-7B, SWE-Bench-Lite, Python only
- notes/items/arxiv-org-abs-2503-09089.md: Table 6, function Acc@10: full 71.5, no entity search 53.3, no BM25 60.2, no graph traversal 66.1, one hop only 66.8

## History
- 2026-11-16 b66: created from the LocAgent repo study
- 2026-11-16 b66: Sources line from the LocAgent paper
- 2026-11-17 f-b66: statement range widened to 11 to 19 points (verifier b66, logs 10304, 10312): removing BM25 cost 11.3 points at function level by the paper's own table
