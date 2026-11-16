---
name: A local hook is skipped by one flag and absent in a fresh clone
aliases: [advisory hook]
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Probing git 2.50.1 with a scratch remote, the pre-push hook received the documented ref lines in six cases, and --no-verify ran no hook at all. A fresh clone has no hook until setup runs.

## Sources
- notes/items/git-scm-com-docs-githooks.md: six probe cases matched the reference page; a seventh (unfetched remote tip) also ran the hook

## History
- 2026-11-16 b7: created from the githooks reference
