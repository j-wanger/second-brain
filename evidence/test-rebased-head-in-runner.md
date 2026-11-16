---
name: Test each PR rebased onto the current main inside the runner, pushing nothing
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Fetch the PR head, check it equals the picked commit, and rebase it onto the picked main inside the CI runner; nothing is pushed, and a rebase conflict fails the test.

## Sources
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: scripts/queue-tree.sh (38 lines)

## History
- 2026-11-16 b41: created from the spool merge-queue post
