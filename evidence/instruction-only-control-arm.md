---
name: Give the control arm the same instruction with the memory empty
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When the memory arm's prompt adds an instruction, such as discussing each memory item every step, run a control with that instruction and empty memory, so the gain is not credited to memory when the instruction caused it.

## Sources
- notes/items/arxiv-org-abs-2509-25140.md: ReasoningBank adds the instruction only when memory exists (inferred from the code path); the note proposes the instruction-only arm, untested

## History
- 2026-11-16 b50: created from ReasoningBank
