---
name: On the last allowed step, tell the agent to stop calling tools and answer
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
On the last allowed step of a capped turn, inject an instruction: no more tool calls, summarize what was found and give a complete final answer now, so a capped turn still ends with an answer.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/agent.ts with maxSteps 20 in tunables.ts (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; final-answer-at-budget-without-tools makes an extra tool-free request and asks for an honest completion claim, this one instructs on the last step inside the cap
- 2026-11-19 b168: moved from limits-outside-the-agent to size-the-step-cap (promotion pass): what the run returns at the cap, not who holds the limit
- 2026-11-19 f-b168: verifier b168 (log 22437): attachment to limits-outside-the-agent restored
- 2026-11-19 f-b168: verifier b168 (log 22437): detached from size-the-step-cap: it decides what a run returns at its cap, not where the cap is set
