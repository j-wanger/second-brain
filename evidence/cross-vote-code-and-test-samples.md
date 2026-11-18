---
name: "Pick code by votes across independent test sets"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Sample several completions and several independently written test sets; run every completion against every set, keep the one passing the most sets, accept it past a threshold and resample the rest. The threshold depends on measured test accuracy.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: src/test_executor_humaneval.py, 3 of 5 sets; bar set from one model's test accuracy
- notes/items/gh-huangd1999-agentcoder.md: 5 completions against 10 designer test sets, each run as a whole file; freeze at 3 of 10, a literal justified by GPT-3.5 tests being about 67% accurate

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
- 2026-11-17 b70: Sources line added, from the AgentCoder repo
- 2026-11-17 b131: Sources line from the AgentCoder repo study
- 2026-11-18 f-b131: huangd1999__AgentCoder line removed (verifier b131, log 18112): the new line repeats the earlier note of the same repository word for word in substance
