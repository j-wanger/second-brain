---
name: Summarize retrieved memories against the current task before acting
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Do not inject retrieved memories raw: retrieve the top 10 by similarity, have a model summarize them against the current scenario, and put only that summary into the acting prompt.

## Sources
- sources/repos/facebookresearch__PAHF.md: agents/base.py retrieves top_k=10 and passes only the model's summary as context (unmeasured)

## History
- 2026-11-17 b125: created from the PAHF repo study
