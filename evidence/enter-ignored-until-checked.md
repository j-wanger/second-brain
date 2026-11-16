---
name: An agent CLI ignored a submit keypress for 30 to 50 seconds
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A coding-agent CLI ignored Enter for 30 to 50 s, so a driver that sent the keypress could not assume the prompt was submitted; it re-presses Enter while the input box still holds the prompt.

## Sources
- notes/items/gh-ark0n-codeman.md: session-submit-verifier; measured by the authors on one date

## History
- 2026-11-16 b36: created from Codeman
