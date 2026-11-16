---
name: The launcher binds routing ids, not the model
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Keep fields that route an answer, such as the run's instance id, out of the tool's arguments; the launcher binds them through the environment. Asked to pass the id, the model hallucinated values and scattered findings into wrong files.

## Sources
- notes/items/gh-alibaba-aacr-bench.md: report tool server docstring; observed by the authors, no count

## History
- 2026-11-16 b36: created from AACR-Bench
