---
name: A hand-written rule filter topped ML classifiers on the eval it was written for
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On one 207-case block-or-allow policy eval, a hand-written keyword and regex filter scored 100.0% precision and recall at under 0.1ms, against 95.9% F1 for a small ONNX model and 90.5% for NLI; the rules were likely fitted to that set.

## Sources
- sources/repos/BerriAI__litellm.md: guardrail BENCHMARKS.md; single policy; the ML rows are earlier iterations; the LLM-judge rows give no accuracy

## History
- 2026-11-17 b89: created from the litellm repo note; fitting limit kept in the statement
