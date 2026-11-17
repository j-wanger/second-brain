---
name: Rewrite the full run record after every step
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
In a finally block after every step, rewrite one trajectory file holding exactly the messages the model saw, cost, call count, exit status, submission, every config and a format version, so the record is current even after a crash.

## Sources
- notes/items/gh-swe-agent-mini-swe-agent.md: mini-swe-agent's save() in agents/default.py; unmeasured
- notes/items/swebench-com-bash-only-html.md: the same agent loop as run on the Bash Only board; step, cost, wall-time and three-format-error limits checked before each query
- sources/repos/SWE-agent__mini-swe-agent.md: add_messages only appends, so the saved trajectory equals the messages sent to the model

## History
- 2026-11-16 b23: created from mini-swe-agent
- 2026-11-17 b78: Sources line from the SWE-bench Bash Only board
- 2026-11-17 b104: Sources line from the mini-swe-agent repo study
