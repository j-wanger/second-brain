---
name: A separate critic judges from end state and task only
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A separate model call at temperature 0 judges success from the end state (inventory, position, chests) and the task only, and returns JSON with reasoning, success and critique.

## Sources
- notes/items/arxiv-org-abs-2305-16291.md: agents/critic.py

## History
- 2026-11-16 b49: created from Voyager
