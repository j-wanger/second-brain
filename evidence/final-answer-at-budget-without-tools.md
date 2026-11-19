---
name: At budget end, ask once for an honest final answer with no tools
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When the tool-call budget runs out, make one more request with no tools, asking for a final answer that claims completion only if the evidence shows it and states what was done, what remains and the next step.

## Sources
- sources/repos/HKUDS__nanobot.md: utils/runtime.py; unmeasured
- sources/repos/jkeskikangas__pi-verified-goal.md: repo study, src/index.ts and src/prompts.ts: on a token budget rather than a tool-call budget, tool calls are blocked and one reply summarizes progress without claiming completion (unmeasured)

## History
- 2026-11-17 b94: created from the nanobot repo note
- 2026-11-17 b134: Sources line from the pi-verified-goal repo study; statement unchanged
- 2026-11-19 b168: moved from limits-outside-the-agent to size-the-step-cap (promotion pass): what the run returns at the cap, not who holds the limit
- 2026-11-19 f-b168: verifier b168 (log 22436): attachment to limits-outside-the-agent restored
- 2026-11-19 f-b168: verifier b168 (log 22436): detached from size-the-step-cap: it decides what a run returns at its cap, not where the cap is set
