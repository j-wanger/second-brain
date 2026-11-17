---
name: Retry an unparseable reply warmer and bill every retry
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
When a model's reply holds no parseable code, repeat the same call with temperature raised a fixed step per retry, and sum token usage over all retries so the run's cost counts every call.

## Sources
- sources/repos/Qijia-He__agent-budget-control.md: data_generation/agents/code_agent.py; one parse retry by default, a 0.2 temperature step

## History
- 2026-11-17 b102: created from the agent-budget-control repo
