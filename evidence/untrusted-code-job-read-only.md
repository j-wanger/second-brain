---
name: The CI job that runs PR code is read-only; writing jobs run main's copy of the script
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
Split CI permissions: the job that runs pull-request code holds read-only repository access, while jobs that write statuses check out the trusted script from main; pull requests from forks are never queued.

## Sources
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: queue.yml permissions; contents read for the test job

## History
- 2026-11-16 b41: created from the spool merge-queue post
