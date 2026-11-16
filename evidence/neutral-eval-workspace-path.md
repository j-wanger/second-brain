---
name: Run evals in a workspace path that names nothing
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run each eval in a neutral workspace path that does not leak words related to the evaluation, such as the task, split or bug name.

## Sources
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: from the post's checklist

## History
- 2026-11-16 b10: created from the eval-sandbox post
