---
name: A fixed pipeline with no agent loop matched open-source agents
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A three-phase pipeline in which the model never chose the next action (localize, repair, validate) fixed 96 of 300 SWE-bench Lite issues (32.0%) at $0.70 each, matching or beating mid-2024 open-source agents.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: 2024 models; the authors admit benchmark leakage
- sources/repos/OpenAutoCoder__Agentless.md: README: 82 Lite fixes (27.3%) at $0.34 per issue, model unnamed; 40.7% Lite and 50.8% Verified with Claude 3.5 Sonnet; single runs

## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
- 2026-11-16 f-b57: Agentless repo Sources line removed (verifier b57, log 8733): the repo note gives other version scores and no agent comparison, so it does not support this statement
- 2026-11-17 b100: Sources line from the Agentless repo study (sources/repos)
