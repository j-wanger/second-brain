---
name: Never defer the ask-the-user tool behind tool search
kind: technique
attached_to:
  - {to: prompt-makes-asking-expected, as: technique}
---
When rarely used tools are replaced by search, describe and call bridge tools over a catalog rebuilt each turn, keep the ask-the-user tool always visible: a catalog stub is not enough for it.

## Sources
- sources/repos/NousResearch__hermes-agent.md: tools/tool_search.py; clarify is left out of the default deferred list after an A/B

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
