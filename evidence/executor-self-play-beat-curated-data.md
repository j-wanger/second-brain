---
name: Executor-checked self-play beat models trained on curated data
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
With 0 curated examples, a model proposing and solving its own code tasks, each checked by a Python executor, reached 50.4 total average (+10.2) on Qwen2.5-7B-Coder, above baselines trained on 10k (47.4) and 22k (47.9) examples.

## Sources
- sources/repos/LeapLabTHU__Absolute-Zero-Reasoner.md: Absolute Zero Reasoner README table; baselines use a different base model (Ins vs Coder), no seeds or trial counts, main branch marked under testing; no arm without the executor

## History
- 2026-11-17 b98: created from the Absolute Zero Reasoner repo study
