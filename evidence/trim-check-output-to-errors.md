---
name: Return only the relevant error lines from a failed check
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
On failure, a verifier pulls only the relevant error lines by regex and returns them; on success it returns one very short line.

## Sources
- notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md: Spotify's verifiers
- notes/items/aider-chat-docs-usage-lint-test-html.md: proposed: send the check name, file, line and message once, without timings or absolute paths; aider sends full output twice
- sources/repos/plasma-umass__coverup.md: CoverUp's clean_error cuts pytest output to what the model needs, and leaves output it does not recognise untouched

## History
- 2026-11-16 b11: created from Spotify's feedback-loops post
- 2026-11-16 b12: Sources line from aider's lint and test loop
- 2026-11-18 b149: Sources line from the CoverUp repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to feedback-names-the-failure (consolidation): a verifier that returns only the relevant error lines names the failure; per-call output, not standing context
