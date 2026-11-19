---
name: Loading standing preferences every session failed its gate
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
---
Loading a standing-preferences page into every session instead of retrieving it gave +4.6 points on one model but -2.4 on another, whose instruction following fell from 91.1% to 85.7%, failing the preregistered gate.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval/decisions/p4-heldout-core; 56 questions from 14 sealed conversations; both intervals cross zero; the cause is untested

## History
- 2026-11-17 b126: created from the gbrain repo study
- 2026-11-17 f-b126: also attached as evidence- (verifier b126, log 17482): one model gained +4.6 from always-loaded content, and both intervals cross zero
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
