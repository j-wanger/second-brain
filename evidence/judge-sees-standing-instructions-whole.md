---
name: Show the judge the agent's standing instructions whole
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When a judge must decide whether text restates something already in context, show it the agent's standing instructions in full, never truncated, and clip received tool text instead.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: efficiency_prompt.py: a policy clipped mid-way would make the judge grade everything after the cut as absent; received text capped at 1200 characters

## History
- 2026-11-17 b131: created from the agent-waste repo study
