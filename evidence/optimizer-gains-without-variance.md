---
name: Prompt optimizer gains were reported without variance on 100 test examples
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A framework's plugged-in optimizers reported gains of 1 to 10 points on 50 validation and 100 test examples per task, with no variance or confidence intervals, and one optimizer scored below baseline on one task (68 vs 69).

## Sources
- notes/items/gh-anative-lab-evoagentx.md: README results table, one agent system on HotPotQA, MBPP and MATH; MIPRO on MBPP
- sources/repos/ANative-Lab__EvoAgentX.md: same README table and 50/100 split; runs, seeds and model not stated

## History
- 2026-11-16 b67: created from EvoAgentX
- 2026-11-17 b86: Sources line from the EvoAgentX repo note
