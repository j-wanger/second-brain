---
name: Detect a stuck run by equality patterns over recent events
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Before each step, check the last 20 events since the last user message: the same action and observation 4 times, the same action failing with the same error more than 3 times, 3 agent messages without action, or A,B,A,B alternation.

## Sources
- notes/items/gh-openhands-software-agent-sdk.md: stuck_detector.py, on by default; a user message resets it; a context-window loop pattern is a stub
- notes/items/gh-openhands-software-agent-sdk.md: events compare by content, ignoring ids, tool-call ids and metrics, with free-text fields such as summary and security_risk stripped so rewording them does not hide a loop

## History
- 2026-11-16 b54: created from the OpenHands Software Agent SDK
