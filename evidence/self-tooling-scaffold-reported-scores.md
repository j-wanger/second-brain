---
name: A self-tooling scaffold reported high solve rates without an ablation
kind: finding
attached_to:
  - {to: write-tools-during-the-task, as: evidence+}
---
A bash-only scaffold that prompts the agent to write its own tools reported 79.2% on SWE-bench Verified with Claude Opus 4.5, 77.4% with Gemini 3 Pro, and 45.8% on SWE-Bench Pro, with no ablation of the tool-making prompt.

## Sources
- sources/repos/OpenAutoCoder__live-swe-agent.md: README; no trial counts, model for the Pro result not named

## History
- 2026-11-17 b100: created from the Live-SWE-agent repo study
