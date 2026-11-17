---
name: A cleanup change adds no tests, wrappers or dependencies by default
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Give a cleanup change a negative-change budget: new tests, wrappers and dependencies default to zero, and the grader's last gate rejects new files, tests, lines or imports.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: SKILL.md and evals/dev-v2-focused/grade_focused.py
- sources/repos/MrZoyo__deslop-GPT.md: repo study of grade_focused.py; violations for new tests, Python LOC growth and new wrappers or abstractions, after the behaviour gate

## History
- 2026-11-16 b37: created from deslop
- 2026-11-17 b99: Sources line from the deslop repo study
