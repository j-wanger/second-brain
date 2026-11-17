---
name: An agent CLI ignored a submit keypress for 30 to 50 seconds
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A coding-agent CLI ignored Enter for 30 to 50 s, so a driver that sent the keypress could not assume the prompt was submitted; it re-presses Enter while the input box still holds the prompt.

## Sources
- notes/items/gh-ark0n-codeman.md: session-submit-verifier; measured by the authors on one date
- sources/repos/Ark0N__Codeman.md: session-submit-verifier.ts, Claude Code 2.1.277: an Enter at 28 s stranded, one at 51 s submitted; re-press while the last composer line holds the first 24 characters; trial count not stated

## History
- 2026-11-16 b36: created from Codeman
- 2026-11-17 b88: Sources line from the Codeman repo; statement unchanged
