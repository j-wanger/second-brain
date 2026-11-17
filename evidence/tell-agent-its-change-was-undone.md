---
name: Tell the agent its last change was undone
kind: technique
attached_to:
  - {to: drop-stale-before-exposure, as: technique}
---
When the user undoes the agent's last commit, tell the model explicitly that the change was hard-reset and to wait for instructions before trying it again.

## Sources
- sources/repos/Aider-AI__aider.md: prompts.py undo_command_reply; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
