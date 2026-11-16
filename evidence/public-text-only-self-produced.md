---
name: A tool that writes public text copies only text it produced, checked by pattern
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
A job that rewrites a public status page copies only text the script wrote itself, such as PR numbers, checked by a regular expression, never free text from the pull requests it reports on.

## Sources
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: the board job rewrites a pinned issue with PR numbers only

## History
- 2026-11-16 b41: created from the spool merge-queue post
