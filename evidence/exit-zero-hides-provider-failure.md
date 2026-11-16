---
name: Read a run's failure from its last message, not the CLI exit code
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
An agent CLI can exit 0 after a failed provider call. Read failure from the last assistant message's stop reason and error, and grade a run only when that shows no error.

## Sources
- notes/items/gh-berriai-litellm.md: LiteLLM's pi harness docstring; claimed against two pi versions only, unverified for others

## History
- 2026-11-16 b21: created from LiteLLM
