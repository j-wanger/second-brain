---
name: Score a reply cut at the output cap as empty
status: dropped
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When a model reply is cut at the output cap, count it as empty rather than salvaging a partial answer from it.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/runner.py

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-16 f-b37: dropped (verifier b37, log 4990): scoring a capped reply as empty scores a measurement failure as no findings, the fail-open shape, not a fail-closed technique; now a case-to-avoid Sources line on fail-loud-on-truncated-reply
