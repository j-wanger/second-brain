---
name: Parsing commands per subcommand cut a hook's false alarms
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On replay of 91 labelled blocks, a 60-line tokenizing parser cut a secret hook's false alarms from 80 to 4 and kept 11 of 11 real hits; a naive split on semicolons kept only 8.

## Sources
- notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md: tuned on the same 91 it was scored on, one labeler, never run live

## History
- 2026-11-16 b35: created from the PreToolUse secret-hook post
