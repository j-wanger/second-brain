---
name: "Sub-agents report every mid-run steering change in their final report"
kind: technique
attached_to:
  - {to: flag-unrequested-changes, as: technique}
---
Tell each sub-agent that mid-run steering outranks its original prompt and that its final report must disclose every steering or direction change it received, so the orchestrator can tell requested changes from drift.

## Sources
- sources/repos/electric-dragon-80000v__pi-cowboy.md: src/prompt/subagent-system-prompt.ts; a prompt rule, unmeasured

## History
- 2026-11-17 b122: created from the pi-cowboy repo note
