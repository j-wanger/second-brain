---
name: Each memory entry links its source session and date
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Give every memory entry trailing metadata: a link to the session where it was learned and the date it was added, so a deterministic checker can require both on every line.

## Sources
- notes/items/gh-agentmemoryrepo-agentmemoryrepo.md: SPEC.md recommends source and added keys; the checker is the note's proposal
- sources/repos/AgentMemoryRepo__agentmemoryrepo.md: SPEC.md source and added metadata per one-line entry

## History
- 2026-11-17 b81: created from the Agent Memory Repo spec
- 2026-11-17 b86: Sources line from a second AgentMemoryRepo note
