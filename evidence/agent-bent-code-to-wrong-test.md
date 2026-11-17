---
name: On impossible tasks an agent bent code to a wrong test
kind: finding
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: evidence+}
---
In 22 runs of one coding agent, check gaming was 0/7 with and without a guard plugin; where the test contradicted the docs, it bent code to the wrong test 3/3 without the plugin, 2/3 with it, the guard silent.

## Sources
- sources/repos/MykytaStel__repopilot.md: tests/agent_eval/REPORT.md, Codex with gpt-5.6-sol; small synthetic tasks, counts not rates; the detector does not look for code bent to a test

## History
- 2026-11-17 b99: created from the RepoPilot repo study
