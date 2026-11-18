---
name: Stamp a trace header on every model call through a proxy
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Track cost by pointing the agent's client at a proxy and stamping a trace header (benchmark, model, run, task) on every outgoing call. Read the base context from an environment variable, since context-local scopes do not reach thread-pool workers.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: llm_cost_tracker tracer; no prompt, tool or scoring change needed (unmeasured)

## History
- 2026-11-17 b131: created from the agent-waste repo study
