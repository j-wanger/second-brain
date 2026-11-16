---
name: Pull requests with a CI restart merged later, correlationally
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
42.01% of manual CI restarts came within 30 minutes and 53.42% within an hour; median merge time was 4h in projects with no restarts, 16h for restart-free PRs in restarting projects, and 48h for PRs with a restart.

## Sources
- notes/items/arxiv-org-abs-2003-11772.md: correlational: PR size, builds per PR and permission waits not controlled; cause may run both ways; the paper also says 54.42% elsewhere

## History
- 2026-11-16 b41: created from the Travis CI restarted-builds study
