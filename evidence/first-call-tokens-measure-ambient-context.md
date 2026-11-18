---
merged_into: first-call-context-ledger-row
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
- 2026-11-17 f-b128: merged into first-call-context-ledger-row (verifier b128, log 17746): the same move, first-call input as the cost of always-loaded context, already held; a separate file was a rival node
