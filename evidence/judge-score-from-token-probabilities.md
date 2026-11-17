---
name: Read a judge's score from its answer-token probabilities
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Constrain the judge to answer with a single token (1 or 2, Yes or No, 1 to 5) and read the token probabilities as its score, instead of one sampled verdict.

## Sources
- sources/repos/ArjunPanickssery__self_recognition.md: prompts.py and experiments.py; the repo states no numbers in text (unmeasured)

## History
- 2026-11-17 b88: created from the self-recognition paper's code repo
