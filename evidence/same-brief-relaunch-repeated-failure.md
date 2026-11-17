---
name: Checkpoint-free retries were 25 of 804 concurrent-run failures; one same-brief relaunch delivered only a manifest
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Among 804 coded concurrent-run failures, 25 fell in the Checkpoint-Free Retry class; in one case four relaunches with the same brief delivered only a manifest file.

## Sources
- notes/items/arxiv-org-abs-2610-10263.md: Checkpoint-Free Retry class; one case described in detail

## History
- 2026-11-16 b43: created from the dynamic-concurrency study
- 2026-11-16 f-b43: name and statement say only what the note gives (verifier b43, log 6182): 25 is the class count; the same-brief relaunch is shown for one case
