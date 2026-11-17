---
name: A 4B model in both roles took a plan-execute team to zero
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence-}
---
On 60 MCP-Atlas tasks, Qwen-4B scored 33.3 alone and 0.0 as planner and executor of a plan-execute team; with a 27B executor the team scored 69.1.

## Sources
- sources/repos/Auto-CAP__AgentCAP.md: docs/ANALYSIS.md, one run per configuration as stated; the authors credit a stronger planner, but the 4B to 27B row changes the executor

## History
- 2026-11-17 b88: created from the AgentCAP repo
- 2026-11-17 f-b88: verifier b88 (log 13246): detached from small-model-for-narrow-helpers (in 4B x 4B the main agent is also 4B, and the 4B planner with a 27B executor scored 69.1); attached as evidence- to fan-out-only-for-separable-work (a split into planner and executor did not pay when both roles were a weak model); name changed from 'A 4B planner took a plan-execute team to zero', since it blamed the planner
