---
name: Swap an over-budget read for a notice on how to retry
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a fresh file read breaks the context budget, replace it with a fixed notice telling the agent how to retry (a smaller offset or limit), never truncate silently, and record the swap so replay matches what the model saw.

## Sources
- notes/items/gh-hkuds-nanobot.md: context_governance.py; unmeasured

## History
- 2026-11-16 b60: created from the nanobot repo study
