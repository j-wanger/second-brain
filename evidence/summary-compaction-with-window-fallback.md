---
name: Summarize at the limit; fall back to dropping old turns
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compact with a model summary, keeping system messages and stripping its scratchpad, once context reaches the window minus 13_000 tokens; after 3 failed summaries in a row, drop about 40% of the oldest non-system messages, in pairs.

## Sources
- sources/repos/NJU-LINK__CodeTracer.md: src/codetracer/agents/compact.py (unmeasured)

## History
- 2026-11-17 b99: created from the CodeTracer repo study
