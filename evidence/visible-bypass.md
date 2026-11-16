---
name: Make a guard's bypass cost a reason and leave a trace
aliases: [audited bypass]
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
When a guard must allow a bypass, require a stated reason and raise an alert, an audit-log entry and an email, rather than a silent click with no reason or alert.

## Sources
- notes/items/docs-github-com-en-code-security-how-tos-secure-your-secrets-prevent-future-leak.md: repository-level push protection asks a reason and alerts; user-level protection needs no reason and raises no alert
- notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md: a commenter's rule, log every bypass as a finding, not a silent pass
- notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md: when a stop guard releases after its one forced retry, the second failure goes into the run's report, not a silent exit 0 (the note's rule)

## History
- 2026-11-16 b7: created from GitHub push protection docs
- 2026-11-16 b35: Sources line added from the PreToolUse secret-hook post
- 2026-11-16 b35: Sources line added from the Evil Martians agent-hooks post
