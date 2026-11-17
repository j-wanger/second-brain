---
name: "Give a model judge a separate rubric per question type"
kind: technique
attached_to:
  - {to: judge-criteria-over-judge-model, as: technique}
---
Give a yes-or-no model judge a separate rubric per question type: forgive off-by-one day counts on temporal questions, pass an update answer holding the latest value, pass abstention when the model says it cannot answer.

## Sources
- notes/items/gh-xiaowu0162-longmemeval.md: src/evaluation/evaluate_qa.py, gpt-4o at temperature 0; judge-human agreement reported by the paper, unverified in the note
- sources/repos/HUST-AI-HYZ__MemoryAgentBench.md: the judge templates forgive off-by-one day counts, pass knowledge-update answers holding the updated value, and check abstention

## History
- 2026-11-17 b69: created from the LongMemEval repo
- 2026-11-17 b94: Sources line from the MemoryAgentBench repo note
