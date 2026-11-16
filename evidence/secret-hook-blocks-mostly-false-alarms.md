---
name: A secret-file hook's blocks were mostly false alarms and stopped no leak
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A secret-file hook blocked 91 of 159,513 shell calls in 31 days; 80 of 91 were false alarms, and none of the 11 real hits would have printed a credential. Excluding test fixtures, 34 of 45 were still false.

## Sources
- notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md: one user, one month, one labeler; every refusal read by hand

## History
- 2026-11-16 b35: created from the PreToolUse secret-hook post
