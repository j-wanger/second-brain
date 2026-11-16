---
name: A bounded re-ask cleared nearly all JSON format failures
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
Of 7,980 single-call reviews asked for JSON-only findings, 121 (1.5%) needed a format re-ask, at most two; only two stayed unread, both cut at the output cap. Text formats drifted, but rarely and recoverably.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/runner.py; no tool-call arm was compared

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
