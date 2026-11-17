---
name: Relaunching a failed sub-agent with the same brief repeated the failure
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Among 804 concurrent-run failures, 25 were retries relaunched with the same brief and no checkpoint; in one case four relaunches delivered only a single manifest file.

## Sources
- notes/items/arxiv-org-abs-2610-10263.md: Checkpoint-Free Retry class; one case described in detail

## History
- 2026-11-16 b43: created from the dynamic-concurrency study
