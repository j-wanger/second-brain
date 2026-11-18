---
name: A figure-grounding check caught about half of provoked fabrications
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
On a provoked corpus with 11 numeric fabrications in 120 episodes, a deterministic check tracing each figure to tool results caught 0.55, with 0 false positives on 55 healthy runs; a statistical behaviour monitor missed numeric hallucination.

## Sources
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: repo README and derail/monitor/grounding_verify.py; qwen2.5:7b and :3b, monetary claims only

## History
- 2026-11-18 f-b158: created (verifier b158, log 20960): split out of small-models-abstained-grounding-verifier-half; the catch rate is the measured result of trace-each-figure-to-tool-results, so it sits on that technique's idea, and the source compares no model judgment, so not on deterministic-baseline-first
