---
name: Agent investigators flag broken tasks, humans review the flags
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
Have investigator agents read each task's repository history, run its tests and analyse failure traces, then have human engineers review the tasks they flag.

## Sources
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: 731 tasks; the agent and human passes disagree by about 7 points; secondary summaries only

## History
- 2026-11-16 b25: created from OpenAI's SWE-bench Pro audit note
- 2026-11-19 b170: also attached to task-instruction-matches-hidden-tests as technique (consolidation): member of the new idea task-instruction-matches-hidden-tests: the audit process that finds mismatched tasks; it stays on measure-checker-on-a-panel
