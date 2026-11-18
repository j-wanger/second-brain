---
name: Keep the agent's own replies in a follow-up's thread history
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When a new session starts from a chat thread, include the agent's own earlier replies, labelled as its own, instead of filtering them out, so a follow-up session, even on another runner, sees the full conversation.

## Sources
- sources/repos/cyrusagents__cyrus.md: SlackChatAdapter.ts labels its messages "assistant (you)"; earlier filtering lost history after a runner change (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
