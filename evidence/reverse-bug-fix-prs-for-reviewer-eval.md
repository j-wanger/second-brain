---
name: Replay merged bug fixes in reverse to test reviewers on real bugs
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Take merged bug-fix PRs, replay each fix in reverse so the bug is back in the diff, open it as a fresh PR, and label each bug with its location, trigger and failure mode.

## Sources
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: 50 PRs from five open-source projects, 122 labelled findings including extra bugs found while labelling

## History
- 2026-11-16 b48: created from Tenki's per-bug reviewer benchmark
