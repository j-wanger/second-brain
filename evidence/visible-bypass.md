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

## History
- 2026-11-16 b7: created from GitHub push protection docs
