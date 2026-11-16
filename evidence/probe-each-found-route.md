---
name: Add a regression probe for each leak route found
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
When a trajectory shows the agent reaching forbidden information by some route, add a regression probe for that route and run the eval again.

## Sources
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: the post gives no probe definition or rerun result

## History
- 2026-11-16 b10: created from the eval-sandbox post
