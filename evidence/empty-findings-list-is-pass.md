---
name: A reviewer returns a findings list; empty means pass
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Have the reviewer return a JSON findings list in which empty means pass, so no verdict word is parsed; a commit that drew findings is never re-reviewed.

## Sources
- notes/items/gh-kkkkhazix-agent-autoloop.md: plugins/delivery/review.ts

## History
- 2026-11-16 b37: created from agent-autoloop
