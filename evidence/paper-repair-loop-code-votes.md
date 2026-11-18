---
name: "A paper's repair loop was resample-and-vote in its code"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A multi-agent coding paper describes test errors fed back to the programmer, but its released code never puts error text in a prompt; it resamples and votes, so reported pass@1 may come from voting.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: read from src/programmer_humaneval.py and test_executor; inferred
- conflicts with: agentcoder-loop-rounds-added-points
- notes/items/gh-huangd1999-agentcoder.md: the HumanEval path resends the identical prompt; the only feedback formatter, fix_bug in the MBPP path, is never called

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
- 2026-11-17 b70: Sources line added, from the AgentCoder repo
- 2026-11-17 b131: Sources line from the AgentCoder repo study
- 2026-11-18 f-b131: huangd1999__AgentCoder line removed (verifier b131, log 18115): same repository, same call_fix_bug observation, now a third source line for one finding
