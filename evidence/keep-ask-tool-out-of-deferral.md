---
name: Never defer the ask-the-user tool behind tool search
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When rarely used tools are replaced by search, describe and call bridge tools over a catalog rebuilt each turn, keep the ask-the-user tool always visible: a catalog stub is not enough for it.

## Sources
- sources/repos/NousResearch__hermes-agent.md: tools/tool_search.py; clarify is left out of the default deferred list after an A/B

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
- 2026-11-17 f-b100: moved from prompt-makes-asking-expected to small-always-loaded-layer (verifier b100, log 14470): which tools stay always loaded is a rule about that layer
