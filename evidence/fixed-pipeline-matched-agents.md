---
name: A fixed pipeline with no agent loop matched open-source agents
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A three-phase pipeline in which the model never chose the next action (localize, repair, validate) fixed 96 of 300 SWE-bench Lite issues (32.0%) at $0.70 each, matching or beating mid-2024 open-source agents.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: 2024 models; the authors admit benchmark leakage
- notes/items/gh-openautocoder-agentless.md: repo README reports 27.3% on SWE-bench Lite at $0.34 per issue (v1.0), and 40.7% Lite and 50.8% Verified with Claude 3.5 Sonnet; the claim that it overfits less than agents is unverified

## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
