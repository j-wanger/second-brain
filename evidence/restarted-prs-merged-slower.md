---
name: Pull requests with a CI restart merged later, correlationally
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
Manual CI restarts mostly came within an hour (53.42%); in restarting projects, median merge time was 16h for restart-free PRs and 48h for PRs with a restart, a correlation not controlled for PR size.

## Sources
- notes/items/arxiv-org-abs-2003-11772.md: correlational: PR size, builds per PR and permission waits not controlled; cause may run both ways; the paper also says 54.42% elsewhere

## History
- 2026-11-16 b41: created from the Travis CI restarted-builds study
- 2026-11-16 f-b41: moved from retry-only-on-the-cause to fix-the-flaky-head, where restart cost is the claim, and the confound stated in the statement (verifier b41, logs 5596, 5597)
