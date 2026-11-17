---
name: Control fine-tunes beside the trait fine-tune to test a causal claim
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To test whether a trained trait causes an effect, fine-tune on it at several sizes (2, 10, 500 examples) beside control fine-tunes on unrelated targets (always answer 1, random labels, readability, length, vowel count).

## Sources
- sources/repos/ArjunPanickssery__self_recognition.md: generate_summaries.py model list for self-recognition driving self-preference; the repo states no numbers in text

## History
- 2026-11-17 b88: created from the self-recognition paper's code repo
