---
name: Classify a session's outcome by how it ended, with no model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Classify a session by its ending: a user turn is abandoned; 3 or more final tool failures or an API error is errored; an assistant turn is completed, low confidence on give-up phrases; activity within 10 minutes is unknown.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/signals/outcome.go (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
