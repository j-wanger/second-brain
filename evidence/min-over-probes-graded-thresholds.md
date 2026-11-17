---
name: A model policy fires on its weakest probe and denies only on strong evidence
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A model policy fires only when every narrow probe holds, taking the minimum probe probability as its evidence; it fires at 0.7 and denies only at 0.85, so moderate evidence warns instead of blocking.

## Sources
- sources/repos/FailproofAI__failproofai.md: decide.ts DEFAULT_THRESHOLDS; the minimum follows a vendor cookbook, since one wrong argument spoils the call; unmeasured in the repo

## History
- 2026-11-17 b93: created from the failproofai repo study
