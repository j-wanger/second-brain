---
name: A code tool batched calls only for the agent that already issued parallel calls
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: evidence+}
  - {to: agent-writes-programs-over-tools, as: evidence-}
---
Under a code tool, one agent's tools per model call fell from 1.35 to 0.89 (0.89 vs 1.33 for a bash-only control), while another agent stayed at 0.28-0.34 in every arm and never batched.

## Sources
- sources/repos/hyang0129__onlycodes.md: q2_token_gap_investigation.md; one model per agent

## History
- 2026-11-17 b131: created from the onlycodes repo study
