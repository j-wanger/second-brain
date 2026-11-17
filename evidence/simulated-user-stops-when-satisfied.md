---
name: A simulated user corrects each turn and stops once satisfied
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
A model playing the user holds the persona's preferences, answers each agent turn with a short correction, and outputs TERMINATE as soon as the task and its preferences are met; the turns taken are scored.

## Sources
- sources/repos/PolarisLiu1__PERMA.md: code/src/prompt.py and evaluation.py; the simulator must never add new requests once satisfied

## History
- 2026-11-17 b102: created from the PERMA repo
