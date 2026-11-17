---
name: A 4B planner took a plan-execute team to zero
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence-}
---
On 60 MCP-Atlas tasks, Qwen-4B scored 33.3 alone and 0.0 as planner and executor of a plan-execute team; with a 27B executor the team scored 69.1.

## Sources
- sources/repos/Auto-CAP__AgentCAP.md: docs/ANALYSIS.md, one run per configuration as stated; the authors credit a stronger planner, but the 4B to 27B row changes the executor

## History
- 2026-11-17 b88: created from the AgentCAP repo
