---
name: Match a command guard's patterns within one subcommand
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Check a shell command per subcommand: tokenize it, split outside quotes, allow-list safe verbs and track loop variables, so the patterns that trigger a block must match in the same subcommand, not anywhere in the string.

## Sources
- notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md: a 60-line Python parser replacing two whole-string grep checks

## History
- 2026-11-16 b35: created from the PreToolUse secret-hook post
