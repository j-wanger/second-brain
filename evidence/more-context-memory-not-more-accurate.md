---
name: The memory method with the most context was not the most accurate
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Few-shot N=64, ACE and MCE injected 17455, 202968 and 114028 context characters, averaged over three datasets; on Symptom2Disease they scored 79.7, 77.8 and 83.0; ACE beat MCE on LawBench (29.0 against 23.0) and USPTO (16.0 against 14.0).

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: reference values hardcoded from an MCE reproduction (Qwen3.5-27B, 3 datasets), not this repo's runs; context characters averaged across datasets; trials not stated

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
- 2026-11-17 f-b106: restated so the context sizes read as three-dataset averages, not Symptom2Disease figures (verifier b106, log 15132)
