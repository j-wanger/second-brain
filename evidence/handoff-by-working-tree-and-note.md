---
name: Hand off by keeping the working tree and one fixed line
kind: technique
attached_to:
  - {to: reset-context-to-break-fixation, as: technique}
---
Restart the next model with only the system prompt, the task and a fixed line: "A previous agent worked on this task. Any file changes it made are still in the working tree. Continue solving the task."

## Sources
- notes/items/arxiv-org-abs-2608-24358.md: the Traj-drop interface; it beat the raw trajectory on escalation, lost on downshift

## History
- 2026-11-16 b59: created from The Handoff Tax
