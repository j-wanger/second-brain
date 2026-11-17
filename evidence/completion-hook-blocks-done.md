---
name: A completion hook decides whether a task may close
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A hook fires when an agent marks a task done; exit code 2 blocks the completion and feeds stderr back to the model, so a check such as the test suite, not the agent's claim, closes the task.

## Sources
- notes/items/code-claude-com-docs-en-agent-teams.md: TaskCompleted hook; the docs' example runs npm test; a TeammateIdle hook likewise keeps a teammate working
- sources/repos/Agile-V__agentic_agile_v.md: a stop hook blocks completion until the task's evidence bundle validates at its risk tier; with the validator CLI absent it allows completion with a warning
- sources/repos/OpenHands__benchmarks.md: ProgramBench stop hook compares the rebuilt binary's output on deterministic probes with the reference byte for byte; exit 2 blocks and the diff goes back

## History
- 2026-11-17 b72: created from Claude Code agent teams docs
- 2026-11-17 b86: Sources line from the Agile-V repo note
- 2026-11-17 b100: Sources line from the OpenHands benchmarks repo study
