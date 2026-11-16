---
name: Only a validated use renews a memory
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Each memory carries an expiry clock (default 90 days) that resets only when the agent validates it and upvotes it; retrieval does not reset it. Past a downvote threshold a memory stops being used, then is deleted.

## Sources
- notes/items/docs-github-com-en-copilot-concepts-agents-copilot-memory.md: Copilot Memory retention and voting; the default moved from 28 to 90 days with no published data, and no ablation isolates expiry or voting

## History
- 2026-11-16 b31: created from the Copilot Memory docs
