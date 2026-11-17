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

## History
- 2026-11-16 b50: created from ReasoningBank
- 2026-11-16 b60: Sources line from the ReasoningBank repo study; statement unchanged
