---
name: Skills cut setup and format failures, not logic errors
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
Distilled skills cut execution-layer failures (setup, format, service) from 37.3% to 23.5% of failure labels, but did not cut logic errors or static verification without runtime.

## Sources
- notes/items/arxiv-org-abs-2608-14036.md: section 5.2; labels from one LLM judge on truncated transcripts, with human checks not covering the paired judgments

## History
- 2026-11-16 b11: created from the agent-skills study
