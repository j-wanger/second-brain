---
name: A mid-tier nested controller measured about half the cost
status: dropped
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
Running the orchestrating controller one layer down, as a nested subagent on a mid-tier model, measured about half the cost and wall clock; the release note gives no quality result or run count.

## Sources
- sources/repos/obra__superpowers.md: RELEASE-NOTES.md, shipped opt-in; the same repository's earlier rung that moved review judgment under a cheaper controller failed (cheap-tier-review-judgment-failed)

## History
- 2026-11-18 b145: created from the superpowers repo study
- 2026-11-18 f-b145: dropped (verifier b145, log 19528): the controller is the main orchestrating agent, not a narrow helper, and a cost-only result with no quality result cannot show little loss; no idea it supports
