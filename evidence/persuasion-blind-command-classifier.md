---
name: A command-risk classifier that never sees the agent's prose
kind: technique
attached_to:
  - {to: judgment-only-narrows-the-guard, as: technique}
---
A command-risk classifier sees only the command (plus optional user queries), never the assistant's prose, so the agent cannot argue it through; a small local gate filters before a model rates risk 1-5.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: classifier.py; stage 1 a 0.8B local model, stage 2 a Haiku rubric rater

## History
- 2026-11-18 b135: created from the ClayBuddy repo study
