---
name: Advance a periodic reviewer cursor only on a successful review
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A periodic reviewer's transcript cursor advances only when a review succeeds, so a failed or skipped run leaves it in place and the next run re-reviews the same range: duplication is preferred over a blind spot.

## Sources
- sources/repos/nirecom__agents.md: docs/architecture/claude-code/supervisor-codex-input.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
