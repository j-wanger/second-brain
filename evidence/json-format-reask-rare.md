---
name: A bounded re-ask cleared nearly all JSON format failures
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: mixed}
---
Of 7,980 single-call reviews asked for JSON-only findings, 121 (1.5%) needed a format re-ask, at most two; only two stayed unread, both cut at the output cap. Text formats drifted, but rarely and recoverably.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/runner.py; no tool-call arm was compared
- sources/repos/ironbee-ai__code-review-benchmarks.md: repo study, docs/LESSONS.md and configs/runs.yaml: re-ask at most twice; a finished reply with broken JSON keeps every complete finding, one cut at the output cap stays empty

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-17 b133: Sources line from the code-review-benchmarks repo study; statement unchanged
- 2026-11-18 x: attached both for and against answers-code-reads-go-through-typed-tools; now one mixed attachment (owner ruling: mixed type)
