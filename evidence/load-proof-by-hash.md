---
name: Confirm by hash what the agent actually loaded
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
After deploying an evolved artifact, have the executor report the sha256 of what it loaded, such as the effective system prompt, and roll back to the prior hash on failure. Refuse to overwrite a target edited by hand.

## Sources
- notes/items/gh-quqxui-rsi-flow.md: RSI-Flow's deploy stage and pi adapter, which records the effective system prompt's sha256 as load proof; unmeasured
- sources/repos/quqxui__RSI-Flow.md: stage 6 requires the backend to confirm the loaded version and compensates only a known version, leaving unknown content for a person

## History
- 2026-11-16 b23: created from RSI-Flow
- 2026-11-18 b150: Sources line from the RSI-Flow repo study; statement unchanged
- 2026-11-19 f-b168: verifier b168 (log 22486): attached to stage-harness-change-live as technique: roll back to the prior hash on failure is the way back; kept on record-harness-version
