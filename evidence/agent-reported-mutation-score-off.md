---
name: The agent's reported mutation score did not match a rerun
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
An agent reported a 96.30% mutation score; the author's own rerun gave 94.44%.

## Sources
- notes/items/testdouble-com-insights-keep-your-coding-agent-on-task-with-mutation-testing.md: one run; the note takes the score from the harness's rerun, never the agent's report

## History
- 2026-11-16 b54: created from Test Double's mutation-testing post
