---
name: A finding blocking in three rounds stops the run
status: dropped
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Track review findings by canonical id; a finding blocking in 3 or more distinct rounds counts as reopened and terminally blocks the run instead of looping, even if it is only a hardening finding.

## Sources
- sources/repos/navels__neal.md: adjudicator/execute.ts and docs/review-convergence.md; unmeasured

## History
- 2026-11-18 b143: created from the neal repo study
- 2026-11-18 f-b143: dropped as a rival of stop-on-repeated-failure-signature, which was checked and whose statement neal's 3-round canonical-id stop supports; Sources line moved there (verifier b143, log 19406)
