---
name: A cheap judge screens each poll tick and fails toward waking
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A cheap judge model screens each poll tick and only a wake answer spends a main-session turn; any failure or unsure answer fires as the ungated timer would, and the judge can never end the loop.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: decisions/points/nudge_wake.py; a wrongly quiet tick stalls work unseen, a wrongly spent tick costs one turn (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
