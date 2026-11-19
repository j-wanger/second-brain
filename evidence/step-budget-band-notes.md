---
name: Escalate step-budget notes by band, then narrow tools at the end
kind: technique
attached_to:
  - {to: size-the-step-cap, as: technique}
---
As a step budget runs out, inject an escalating note only on the step its band changes, so the prompt cache holds. In the last 2 steps, restrict tools to the done tool, or nudge a text-answer agent to answer.

## Sources
- sources/repos/kodustech__kodus-ai.md: budget.policy.ts and the force-finalize policies; the text-answer variant removes tools only on the final step (unmeasured)

## History
- 2026-11-18 b136: created from the kodus-ai repo study
- 2026-11-19 b168: moved from limits-outside-the-agent to size-the-step-cap (promotion pass): how a run approaches and ends at the cap, not who holds the limit
