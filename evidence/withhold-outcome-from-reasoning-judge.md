---
name: Show a reasoning-labelling judge only what preceded the reasoning
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
A judge labelling a turn's reasoning gets only what the model saw before reasoning; the prompt builder never reads the round, the benchmark, the outgoing tool call or what happened after, so labels cannot follow the outcome.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: utility_prompt.py and TAXONOMY.md 3.1; the withheld tool call is kept as an independent cross-check (specified, labelling not yet implemented)

## History
- 2026-11-17 b131: created from the agent-waste repo study
