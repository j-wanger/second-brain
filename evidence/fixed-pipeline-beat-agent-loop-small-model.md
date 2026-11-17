---
name: With an 8B model, a fixed pipeline beat agent-controlled loops
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
With an 8B model writing API tests, a fixed pipeline caught 12.0% of planted bugs, a single tool-using ReAct agent 5.0% and multi-persona agents with a blackboard 3.5%; the model wrote tool calls as plain text or stopped early.

## Sources
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: mid-project report; FastAPI vague, 63 requirements, single runs; the same rules were enforced inside the tools in every arm; noise about 2.5 points; preliminary

## History
- 2026-11-17 b105: created from the Requirements-as-the-Oracle repo study
