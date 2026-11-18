---
name: A CLI's own prompt and tool schemas made up most of a reviewer's input, resent every call
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A single-turn reviewer session through one coding CLI measured 32,119 prompt tokens (mean of five); 83% was the CLI's own system prompt and tool schemas, resent on each of the 9 to 20 calls each reviewer made.

## Sources
- sources/repos/VirtusLab__orca.md: run-cost study 06; five single-turn sessions for the size, one further run in the same repository for call counts; Claude Code backend

## History
- 2026-11-17 f-b108: created (verifier b108, log 15406): one harness's reviewer session does not support first-call-tokens-by-harness's five-harness spread, so the measurement is its own finding
