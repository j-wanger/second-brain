---
name: A fresh subagent context still carried host instruction files
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
An issue reports that Codex CLI 0.166.0 gave reviewer subagents the project and user AGENTS.md despite fork_turns set to none, and Antigravity CLI injected AGENTS.md and GEMINI.md: fresh conversation context did not exclude instruction files.

## Sources
- sources/repos/google__elephant-goldfish-model.md: docs/harnesses.md; reported in an issue, not verified by the repo's tests, which check parent-turn isolation only

## History
- 2026-11-17 b129: created from the Elephant-Goldfish repo study
