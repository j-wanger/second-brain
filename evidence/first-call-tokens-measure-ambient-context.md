---
name: Measure ambient context from the first model call
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Measure the always-loaded context (system prompt, tools, memory) as the input plus cache-read tokens of a run's first model call, which fires before any conversation history accumulates.

## Sources
- sources/repos/github__gh-aw.md: ADR 27137 and token_usage_parse.go; read, not run

## History
- 2026-11-17 b128: created from the gh-aw repo study
