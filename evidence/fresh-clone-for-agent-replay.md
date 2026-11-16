---
name: Replay old work in a fresh clone, not a worktree
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
When an agent replays old work, give it a fresh clone at the old base with only that ref. Git worktrees share one object store, so the agent could read the branch holding the later fix.

## Sources
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: inferred by the note author from how worktrees work; not tested
- notes/items/arxiv-org-abs-2605-06125.md: TEBench's worktrees share the object store holding the answer commit; the released prompt lacks the stated don't-read-past-HEAD line

## History
- 2026-11-16 b10: created from the eval-sandbox post
- 2026-11-16 b33: Sources line added from TEBench
