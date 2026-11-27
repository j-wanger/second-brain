---
name: Check the assembled change after its slices pass
aliases: [whole-delta review, capstone review]
kind: process
parent: null
theme: verification
io: {input: "a change built and reviewed slice by slice", operation: "review the assembled change as one delta before release", output: "defects the per-slice reviews passed"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
---
When a change is built and reviewed slice by slice, check the assembled result against the requirements before it ships. Passing slice reviews do not establish the whole; a focused integration review may suffice.

## Implementations
- sources/repos/Fission-AI__OpenSpec.md: a capstone gauntlet reviews the whole delta against main with four mechanisms after every slice passed its own reviews; its result is held as whole-delta-gauntlet-found-more (evidence+)
- sources/repos/VirtusLab__orca.md: Orca reviews each task once, then runs a review-and-fix loop over everything since the run's start commit, capped at 5 rounds, with leftover findings listed in the PR body (unmeasured)

## History
- 2026-11-17 f-b93: created (verifier b93, log 13786): no idea covered reviewing the whole change after per-part reviews, and union-of-checkers-catches-more needs per-mechanism attribution the source lacks; whole-delta-gauntlet-found-more reattached here
- 2026-11-17 b108: Implementations line from the Orca repo
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/8 (sources/owner/2026-11-26-walkthrough-verification-8-dividing-and-routing-work.md); reviewer-accepted wording (review/verification-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
