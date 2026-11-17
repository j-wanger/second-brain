---
name: Keep the retry count in the one record a context reset keeps
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Store the retry attempt count in the metadata of the kickoff message, the only message that survives a conversation reset, rather than in runner memory.

## Sources
- notes/items/gh-aaif-goose-goose.md: goose recipe retry, reset_conversation

## History
- 2026-11-17 b75: created from goose
