---
name: Keep long-term memory in a store no single agent harness owns
aliases: [host-agnostic memory, one store many hosts]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: memory-recall-misses, role: primary}
relations: []
---
Keep an agent's long-term memory in a store that no single harness owns, such as plain files with a rebuildable index, so what one agent harness writes another can find.

## Implementations
- sources/repos/tigerless-labs__agent-memory.md: a host-agnostic memory runtime keeps markdown files as truth with a rebuildable SQLite index, and each host's own CLI writes to it at conversation boundaries (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: Basic Memory keeps Markdown notes as the source of truth, indexed for search and served over MCP, with hooks for Claude Code, Codex and Pi that brief each session and write checkpoint notes (unmeasured)

## History
- 2026-11-18 f-b159: created (verifier b159, log 21237): the b159 store_gap said no idea covers memory kept host-agnostic so several agent harnesses share one store, and PROCESS resolves such a gap as new; the cross-host result moved off memory-index-retrieve-read into the finding one-memory-store-shared-across-three-hosts
- 2026-11-22 b176: second independent source sources/repos/basicmachines-co__basic-memory.md (second-source pass; both verifiers accepted)
