---
name: A circuit breaker on an advisory model call skips advice, never work
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Count timeouts, network failures and rate-limit or overload responses in a row; at 5 the breaker opens for 600 s, plus an optional daily cap. While open, the advisory request is skipped and the work goes on.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: src/oah/rerank/circuit.py (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
