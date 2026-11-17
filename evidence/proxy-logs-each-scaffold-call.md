---
name: Capture any scaffold's trajectory at a logging proxy
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Point each agent scaffold's model base URL at a logging proxy that writes every request and response to a per-task JSONL file, so trajectories are captured the same way whatever the scaffold; calls to a named side model are excluded.

## Sources
- sources/repos/MiniMax-AI__mini-vela.md: proxy/trajectory_logger.py and scaffolds/claudecode.py; the task id is passed through a shared file (unmeasured)

## History
- 2026-11-17 b99: created from the mini-vela repo study
