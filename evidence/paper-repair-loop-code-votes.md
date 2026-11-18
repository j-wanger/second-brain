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
- sources/repos/huangd1999__AgentCoder.md: second study: the README promises executor feedback, but call_fix_bug submits plain fetch_completion, so the loops only resample

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
- 2026-11-17 b70: Sources line added, from the AgentCoder repo
- 2026-11-17 b131: Sources line from the AgentCoder repo study
