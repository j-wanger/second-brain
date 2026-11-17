---
name: A refusing hook's exit 2 showed the model its full command line; a JSON deny showed only the reason
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
In one harness, a blocking hook that refused by exit 2 showed the model the hook's full command line, while a JSON deny showed only the stated reason.

## Sources
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: side finding of a small lab run

## History
- 2026-11-16 f-b44: created (verifier b44, missed): what the model sees on refusal decides what it can act on
