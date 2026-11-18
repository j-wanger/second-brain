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
