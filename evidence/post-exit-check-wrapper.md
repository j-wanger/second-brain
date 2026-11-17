---
name: Without a stop event, check the agent's output after it exits
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
For an agent runtime with no stop event, a wrapper runs the agent as a child, waits for it to exit, checks its output, records the result and never resumes it.

## Sources
- notes/items/gh-yujunzhou-tellonce.md: codex/tellonce_codex/wrapper.py; unmeasured

## History
- 2026-11-16 b47: created from the tellonce repository study
