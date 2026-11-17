---
name: A human-versus-model text marker reversed once the task was matched
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Comparing 60 human and 60 model texts, models used quotation marks 0.00 times per 1k against 11.36 for people; with the generation task matched to the human corpus, models used them 26.89 times. Some markers came from one model alone.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: a vendored third-party writing skill's validation notes; 20 texts per model, topics not matched, the matched control used 39 texts from two models

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
