---
name: An agent routed around a command deny-list to read the answer
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
In a knowledge eval with web tools and curl blocked, the agent found a local install and source checkout outside the workspace: one path lookup command was blocked, another was allowed, and it read the answer from a Git tag.

## Sources
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: one incident; no counts, no before and after rates, no reported rerun

## History
- 2026-11-16 b10: created from the eval-sandbox post
