---
name: Two-phase offline memory, extraction then consolidation
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Build memory offline in two phases: extract a raw memory from each finished session, then have one consolidation agent merge the raw memories into the shared memory files.

## Sources
- sources/repos/openai__codex.md: codex-rs/memories/README.md; the consolidator runs with no approvals, no network, local writes only and delegation disabled, pointed at a diff of the memory folder (unmeasured)
- sources/repos/openai__openai-agents-python.md: docs/sandbox/memory.md: the session is truncated to 150_000 tokens with an omission marker before extraction, and consolidation keeps only the newest 256 raw memories by default (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Codex repo study
- 2026-11-18 b146: Sources line from the OpenAI Agents SDK repo study
