---
name: Store each lesson as a titled, short, task-free item
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
Distil at most 3 items per trajectory, each a title, a one-sentence description and 1-3 sentences of content, with task-specific strings forbidden; use separate extraction prompts for successful and failed runs.

## Sources
- notes/items/arxiv-org-abs-2509-25140.md: ReasoningBank memory/instruction.py, SUCCESSFUL_SI and FAILED_SI prompts
- notes/items/gh-google-research-reasoning-bank.md: induce_memory.py picks SUCCESSFUL_SI or FAILED_SI; items appended to a JSONL file
- sources/repos/KangsanKim07__MemoryTransferLearning.md: Memory Transfer Learning writes one insight per run (title, one-sentence description, 1-3 sentence content) with success and failure prompts, forbidding specific files, queries or strings

## History
- 2026-11-16 b50: created from ReasoningBank
- 2026-11-16 b60: Sources line from the ReasoningBank repo study; statement unchanged
- 2026-11-17 b97: Sources line from the Memory Transfer Learning code repo
