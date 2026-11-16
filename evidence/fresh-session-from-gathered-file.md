---
name: Start fresh from a file gathered in a separate session instead of compacting
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Instead of compacting a long session, gather the needed context in a separate session that ends by writing a file, then start a fresh session from that file.

## Sources
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: the author's own workflow; unmeasured

## History
- 2026-11-16 b39: created from the pi post
