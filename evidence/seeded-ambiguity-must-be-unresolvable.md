---
name: A seeded spec flaw counts only if nothing else resolves it, and model-made seeds failed
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
Making spec text vague did not trigger questions, because examples and the signature still gave the answer away; model-generated edits likewise failed to force a question, so seeds were hand-made with explicit alternatives.

## Sources
- notes/items/arxiv-org-abs-2406-00215.md: Sections 2.1 and 5.2; rejected model edits kept in auto_modified_problems/

## History
- 2026-11-16 b41: created from the HumanEvalComm paper
