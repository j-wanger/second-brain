---
name: Bound every wait on a child process, including its shutdown
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Give every request to a child server its own timeout, since one awaited reply with none lets a hung server hang the caller. Stop it by a ladder: shutdown request, then terminate, then kill the process tree, each step timed.

## Sources
- notes/items/gh-microsoft-multilspy.md: multilspy's transport shuts down with a 30 s wait, then terminate, then tree kill; its async send_request has no timeout, only the sync wrapper does (read in code, unmeasured)

## History
- 2026-11-17 b71: created from multilspy
