---
name: Curate memory with an agent holding atomic edit and search tools
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
Make the memory curator an agent with atomic add, update, remove and tag tools plus read-only search over the live store, instead of a one-shot plan applied afterwards that cannot inspect the store or dedupe before adding.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: sm_tools.py and ACE_DECISIONS.md; the reflector stays analysis-only (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
