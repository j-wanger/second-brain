---
name: Nudge a turn without tool calls, stop after three
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When a turn makes no valid tool call, the loop appends a nudge to call a tool or finish; after 3 consecutive such rounds it stops, inside a cap of 100 model requests.

## Sources
- sources/repos/alibaba__open-code-review.md: llmloop/loop.go and task_template.json

## History
- 2026-11-17 b112: created from the open-code-review repo study
