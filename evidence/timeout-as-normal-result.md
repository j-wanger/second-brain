---
name: A bounded wait returns a timeout as an ordinary answer
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A wait on an agent returns a timeout as a normal result (success status, timed out true), clamped to a fixed maximum under waiter caps, and callers loop short waits rather than hold one long one.

## Sources
- notes/items/gh-ark0n-codeman.md: waits clamped to 600 s; read, not run

## History
- 2026-11-16 b36: created from Codeman
