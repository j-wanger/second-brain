---
name: A serial merge queue for parallel agent PRs ran stably at about the same merge rate
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
On one repo where several agent loops opened pull requests, a serial queue testing each PR on current main ran 1,358 times (last 100: 93 successes, 7 cancels); 332 PRs merged since launch against 360 in the prior 30 days.

## Sources
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: one user-owned repo, 14 Oct to 10 Nov; the note infers the queue is stable but did not raise throughput; no controlled comparison

## History
- 2026-11-16 b41: created from the spool merge-queue post
