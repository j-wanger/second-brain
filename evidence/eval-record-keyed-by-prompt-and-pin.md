---
name: Key each eval record by prompt hash, parameters and provider pin
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Store each eval record with its prompt hash, parameters and provider pin; re-run a record whose key does not match instead of mixing it with the rest, and resume an interrupted run rather than restarting.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/runner.py
- sources/repos/ironbee-ai__code-review-benchmarks.md: repo study: runner.py _needs_run redoes a stored run when forced, replyless, or made with another prompt hash, parameters or provider pin

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-17 b133: Sources line from the code-review-benchmarks repo study; statement unchanged
