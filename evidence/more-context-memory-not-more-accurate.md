---
name: The memory method with the most context was not the most accurate
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On Symptom2Disease, few-shot N=64 scored 79.7 with 17455 average context characters, ACE 77.8 with 202968 and MCE 83.0 with 114028; ACE beat MCE on LawBench (29.0 against 23.0) and USPTO (16.0 against 14.0).

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: reference values hardcoded from an MCE reproduction (Qwen3.5-27B, 3 datasets), not this repo's runs; context characters averaged across datasets; trials not stated

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
