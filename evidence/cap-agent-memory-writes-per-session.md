---
name: Cap the agent's memory writes per session and route shared ones to review
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Cap the memory records an agent may write in one session (20 records, 5 pending proposals); repository facts and directives it writes are proposed for maintainer approval before they take effect.

## Sources
- sources/repos/open-inspect__background-agents.md: MEMORY_AGENT_WRITE_QUOTAS in packages/shared/src/types/memories.ts and docs/MEMORY.md (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
