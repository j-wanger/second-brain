---
name: A command-prefix deny rule let several push spellings through
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
A correct command-prefix deny rule for git push stopped 8 of 14 push spellings; git -c, a quoted push, sh -c, eval and a script all pushed.

## Sources
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: the author's companion git push post

## History
- 2026-11-16 b44: created from the rulestack CLAUDE.md rule vs hook post; a command-text matcher is skippable, so it is advisory, not a fence
