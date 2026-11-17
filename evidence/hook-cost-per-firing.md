---
name: A text rule cost tokens every request; a hook cost a round trip when it fired
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
A 33-word text rule added 58 to 70 tokens per request; a blocking hook cost nothing until it fired, then about 16,000 tokens for an extra round trip, while runs varied by 50,000 tokens.

## Sources
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: the note: token cost alone is a weak reason to cut text

## History
- 2026-11-16 b44: created from the rulestack CLAUDE.md rule vs hook post; moving a rule into a hook is judged by the whole run, not the per-request saving
