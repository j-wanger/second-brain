---
name: Keep elevated setup apart from the unelevated runner
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Put the one-time elevated setup in a separate binary and start each command through an unelevated runner that restricts its own token before launching it, so a single run cannot use setup privileges.

## Sources
- notes/items/openai-com-index-building-codex-windows-sandbox.md: setup_main is elevated once; codex-command-runner runs as the sandbox user and restricts its token; unmeasured

## History
- 2026-11-16 b25: created from the Codex Windows sandbox post
