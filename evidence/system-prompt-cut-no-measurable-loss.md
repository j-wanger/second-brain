---
name: A vendor cut most of its agent's system prompt with no measured loss
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
A coding-agent vendor removed over 80% of its system prompt with no measurable loss on its internal evals; the evals are unnamed and specific to its models.

## Sources
- notes/items/addyosmani-com-blog-audit-your-agent-files.md: the prompt-cut post the article links; vendor claim

## History
- 2026-11-16 b40: created from Osmani's agent-file audit post
