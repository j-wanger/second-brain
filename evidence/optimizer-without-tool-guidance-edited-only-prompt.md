---
name: An optimizer with guidance only for prose edited only the prompt
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
When agent-driven mode bypassed the shared optimizer-context assembler, 4 of 4 candidates in two CI runs edited only the prompt file of a prompt-plus-tools capability, because the agent had guidance for prose and none for the tool code.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/AGENT_ORCHESTRATION.md; two CI runs, 4 candidates; model not stated

## History
- 2026-11-18 b156: created from the cap-evolve repo study
