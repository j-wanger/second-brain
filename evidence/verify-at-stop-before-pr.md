---
name: Run every relevant verifier at the agent's stop, before a PR opens
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
The harness runs every relevant verifier when the agent stops, before a pull request can open; any failure means no pull request.

## Sources
- notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md: Spotify's background coding agent, using the agent's stop hook

## History
- 2026-11-16 b11: created from Spotify's feedback-loops post
