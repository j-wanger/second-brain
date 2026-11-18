---
name: Let the agent stop only once an artifact keyed to the run exists
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A stop hook does not trust the agent's claim that the work was reviewed; it checks that one artifact keyed by the run ID exists, and blocks the end of the turn until it does.

## Sources
- notes/items/gh-hamelsmu-claude-review-loop.md: plugins/review-loop/hooks/stop-hook.sh, a two-phase state machine checking reviews/review-<id>.md; read, not run
- sources/repos/hamelsmu__claude-review-loop.md: the addressing phase allows exit only once reviews/review-<REVIEW_ID>.md exists; the agent cannot skip the review

## History
- 2026-11-17 b82: created from the claude-review-loop repo study
- 2026-11-17 b130: Sources line from the claude-review-loop repo study
