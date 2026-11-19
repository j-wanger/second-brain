---
name: "Shadow-run a candidate model on a sample of live work"
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
Run a second agent on another model over a sample of live work with the same prompt and context; it never acts, and what it would have output is stored for offline comparison.

## Sources
- notes/items/gh-langchain-ai-open-swe.md: Open SWE review/shadow.py

## History
- 2026-11-16 b28: created, from Open SWE
- 2026-11-19 f-b168: verifier b168 (log 22486): attached to stage-harness-change-live as technique: a shadow stage that never acts; kept on select-changes-with-the-deployed-agent
