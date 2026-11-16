---
name: Let a deterministic trigger pick which passes a person reads
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Flag surprising passes by rule, such as a variant beating the champion by a set margin or a result the inputs alone cannot explain, and have a person read those trajectories before counting them.

## Sources
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: the note author's design; the post itself only says to treat surprising passes as hypotheses

## History
- 2026-11-16 b10: created from the eval-sandbox post
