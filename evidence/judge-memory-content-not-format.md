---
name: Judge retrieved memory on its content, not its format
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
A model judge grades retrieved memory 1 to 4 on coverage of the ground-truth preferences, accuracy including invented or since-changed preferences, and noise, ignoring whether it is a summary, an entry or raw dialogue.

## Sources
- sources/repos/PolarisLiu1__PERMA.md: code/src/prompt.py memory-quality judge prompt

## History
- 2026-11-17 b102: created from the PERMA repo
