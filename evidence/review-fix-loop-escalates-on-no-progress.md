---
name: Escalate a review-fix loop when blockers stop falling
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Escalate when the open blocking count has not fallen over 3 review rounds or one finding stays open 3 rounds; at the round cap exit as capped, not converged; a missing reviewer halts the loop rather than being imitated inline.

## Sources
- sources/repos/trailofbits__skills.md: plugins/code-improver/workflows/improve.js and README.md (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
