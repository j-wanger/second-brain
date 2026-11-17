---
name: Nudge once at the error-streak threshold, then stop the run
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When an error streak reaches its threshold, inject one message telling the agent to try a different approach; never re-nudge the same streak, and mark the run stuck, a terminal state, after one more repeat.

## Sources
- notes/items/gh-openhands-software-agent-sdk.md: get_action_error_nudge and _check_stuck_or_nudge; the nudge remembers the error event id; unmeasured

## History
- 2026-11-16 b54: created from the OpenHands Software Agent SDK
