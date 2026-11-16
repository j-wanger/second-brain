---
name: Run one reviewer per required property
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
After static checks, run several reviewer agents in parallel, each checking one property (no additions, preserved semantics, no intent drift, no leftover agent comments); any failure abandons the change before a person sees it.

## Sources
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: CodeCourt, four reviewers

## History
- 2026-11-16 b40: created from Uber's AutoClean post
