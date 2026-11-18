---
name: A loopback gateway holds the keys and the call budget for a self-modifying agent
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
  - {to: limits-outside-the-agent, as: technique}
---
The self-modifying agent and every harness it trials know only a loopback gateway URL; the gateway holds the keys, relays and records each model call, and answers 429 once the step's call budget is spent.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/beta/reefine/agent_gateway.py (unmeasured)
- sources/repos/code-philia__Req2Test-Bench.md: a relay holding the API key answers the 201st model call with 429, and the harness stops the agent and scores what it wrote

## History
- 2026-11-17 b95: created from the Reef repo study
- 2026-11-17 b119: Sources line from the Req2Test-Bench repo; statement unchanged
