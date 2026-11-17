---
name: Pull requests with a CI restart merged later, correlationally
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
42.01% of manual CI restarts came within 30 minutes and 53.42% within an hour; median merge time was 4h in projects with no restarts, 16h for restart-free PRs in restarting projects, and 48h for PRs with a restart.

## Sources
- notes/items/arxiv-org-abs-2003-11772.md: correlational: PR size, builds per PR and permission waits not controlled; cause may run both ways; the paper also says 54.42% elsewhere

## History
- 2026-11-16 b41: created from the Travis CI restarted-builds study
- 2026-11-16 f-b41: moved from retry-only-on-the-cause to fix-the-flaky-head, where restart cost is the claim, and the confound stated in the statement (verifier b41, logs 5596, 5597)
- 2026-11-16 f-fix-b43: original numbers restored (verifier fix-b43, log 6848): the rewrite dropped the 42.01% and 4h figures; the confound stays in the name and Sources; attachment to fix-the-flaky-head kept
