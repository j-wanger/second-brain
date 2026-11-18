---
name: Spent budget ends the run; a full window only triggers compaction
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Keep two limits apart: exhausting the run's token or request budget (500_000 tokens, 50 requests by default) ends it with a fallback output marked as a timeout, while reaching the context window triggers compaction and the run continues.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: ace/core/recursive_agent.py and RR_DESIGN.md (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
