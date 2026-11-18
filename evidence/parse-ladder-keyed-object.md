---
name: Parse model JSON with a ladder ending at the object holding the key
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse a model's JSON reply in steps: whole text, fences stripped, widest brace span, then the last object holding the expected key; repair bad escapes and keep each complete item.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/prompt.py; the note warns that "last JSON object wins" suits scoring but could accept an unintended verdict in a gate (unmeasured)
- sources/repos/shubmittal__agent-horizon-degradation.md: code/runner.py extract_json returns the last object holding the wanted key, since models that replay the exchange end with the operative one; invalid replies get a fixed reminder (unmeasured)

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-17 b133: Sources line from the code-review-benchmarks repo study; statement unchanged
- 2026-11-18 f-b133: ironbee-ai__code-review-benchmarks line removed (verifier b133, log 18319): the parse-ladder statement is a four-step ladder ending at the last object holding the expected key with escape repair; the judge proxy only falls back from the step's parse to the last JSON object of any shape, so it shares the topic, not the statement
- 2026-11-18 b155: Sources line from the agent-horizon-degradation repo study
