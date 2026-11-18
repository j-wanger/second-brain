---
name: Count a learned rule as used when it was injected, not when cited
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Record every learned rule rendered into the agent's prompt and bump its use count; do not scan the agent's reasoning for rule citations, which is fragile and biased because agents forget to cite rules they used.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: ace/steps/agent.py and ACE_DECISIONS.md, which replaced the earlier citation scan (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
