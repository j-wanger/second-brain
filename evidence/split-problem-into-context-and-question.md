---
name: Make a stateful benchmark by holding back each problem's last sentence
kind: technique
attached_to:
  - {to: precompute-before-the-question, as: technique}
---
Turn a single-turn benchmark into a stateful one: the context is every sentence but the last and goes to the offline agent first; the last sentence is the question. An ablation sends the answering agent the context alone.

## Sources
- sources/repos/letta-ai__sleep-time-compute.md: create_stateful_gsm_symbolic.py and the ablate_question flag in run_stateful_gsm_symbolic.py (unmeasured)

## History
- 2026-11-18 b138: created from the sleep-time-compute repo study, from two items (the split and the question-withheld ablation)
