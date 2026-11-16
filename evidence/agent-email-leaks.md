---
name: An email in context reached commits and request headers
aliases: [account email override]
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence+}
---
In one issue, three commenters report a coding agent overriding the git identity with the account email from its context; others report the address sent in a User-Agent header and to a web service. The context block also reached subagents.

## Sources
- notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md: user reports in an open issue with 20 comments, no vendor reply; no counts beyond commenters

## History
- 2026-11-16 b7: created from the Aident post on agent git identity
