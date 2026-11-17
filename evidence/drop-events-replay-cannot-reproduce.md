---
name: Drop a recorded check whose replay does not reproduce its result
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before classifying a recorded validation event, replay it on the captured candidate state; if the replay disagrees with the captured result, treat the event as flaky and drop it.

## Sources
- notes/items/arxiv-org-abs-2607-28871.md: validation-evidence replay study: the S-state replay rule

## History
- 2026-11-16 b62: created, from arXiv 2607.28871; a replay that reproduces recorded results checks the instrument
