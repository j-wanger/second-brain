---
name: Toggle only the irrelevant context, focused versus full prompt
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Measure what irrelevant context costs by holding the task fixed and toggling only the irrelevant material: a focused prompt with just the relevant content against the full history.

## Sources
- notes/items/gh-chroma-core-context-rot.md: experiments/longmemeval/
- sources/repos/chroma-core__context-rot.md: the repo study; full input is the 113k-token LongMemEval history

## History
- 2026-11-17 b81: created from Chroma's context-rot repo
- 2026-11-17 b118: Sources line from the context-rot repo study; statement unchanged
