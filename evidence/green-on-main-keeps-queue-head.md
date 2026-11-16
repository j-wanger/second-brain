---
name: The PR already green on current main keeps the head of the merge order
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Order parallel pull requests oldest first, but a PR already testing or green on the current main keeps the head; others wait, told their place, and a red PR is skipped until its author pushes.

## Sources
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: queue.sh pick; the note's own use is the ordering rule alone, to avoid a wasted round where one branch merges main and another then lands (inferred)

## History
- 2026-11-16 b41: created from the spool merge-queue post
