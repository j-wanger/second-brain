---
name: A killed eval run's empty result read as a pass
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A killed eval run left an empty result that read as a pass; a stop guard was added because of it.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: the stop guard's stated reason; a separate release made a run fail when any case exits non-zero, not tied to this failure by the note

## History
- 2026-11-16 b45: created from the agent-eval-harness study
- 2026-11-16 f-b45: statement drops the link to the non-zero-exit change (verifier b45, log 6587): the note ties only the stop guard to the killed run
