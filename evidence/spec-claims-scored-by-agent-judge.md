---
name: Score an implementation per atomic spec claim with a tool-using judge
kind: technique
attached_to:
  - {to: judge-criteria-over-judge-model, as: technique}
---
Have a model split the spec into atomic, independently checkable claims about wiring rather than configurable numbers. Per claim, a coding agent searches the implementation under a tool-call cap and scores 0-4, from absent to faithful.

## Sources
- sources/repos/lunaryan__drift-benchmark.md: evaluation/component_extractor.py and faithfulness_scorer.py; at most 8 tool calls, then score 0 if not found; up to 3 retries on unparseable JSON

## History
- 2026-11-18 b139: created from the drift-benchmark repo study
