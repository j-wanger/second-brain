---
name: State the turn budget and remind the agent to submit
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
State the turn budget and remind the agent to call the submit tool before the limit, at start or when a set number of turns remain.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: system_prompt.j2 and the prompt-sensitivity section; a fixed exact turn count could cut useful work short (inferred)
- sources/repos/pepealonso95__TDAD.md: qwen_mini_interface.py appends to every observation a step counter, a warning in the last 5 steps, and a reminder of the exact submit command (unmeasured)
- sources/repos/stanfordnlp__dspy.md: react_v2.py puts a turn_budget input in every model call, such as Turn 3 of 10 (7 more after this one), then forces a final submit call (unmeasured)

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
- 2026-11-18 b148: Sources line from the TDAD repo study
- 2026-11-18 b157: Sources line from the DSPy repo study; statement unchanged
