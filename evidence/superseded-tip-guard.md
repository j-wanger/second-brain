---
name: Before a rerun, check the run's commit is still the branch head
aliases: [superseded-tip guard]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
  - {to: bind-check-to-hash, as: technique}
---
Before any rerun, read the current branch head; if it is no longer the run's commit, stop with "superseded" and never rerun. It costs one extra read per rerun decision, not per poll.

## Sources
- notes/items/docs-github-com-en-actions-writing-workflows-choosing-what-your-workflow-does-co.md: proposed fix of about 5 to 10 lines, with a test that replays the incident timeline

## History
- 2026-11-16 b7: created from the GitHub Actions concurrency docs
