---
name: Return only the relevant error lines from a failed check
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
  - {to: keep-loaded-context-small, as: technique}
---
On failure, a verifier pulls only the relevant error lines by regex and returns them; on success it returns one very short line.

## Sources
- notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md: Spotify's verifiers

## History
- 2026-11-16 b11: created from Spotify's feedback-loops post
