---
name: Mutation score also tracks real faults weakly once size is fixed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: mixed}
---
A follow-up found mutation score also correlates only weakly with real faults once suite size is controlled, yet suites picked by mutation score still found more real faults than random suites of the same size.

## Sources
- notes/items/doi-org-10-1145-2568225-2568271.md: Papadakis et al., ICSE 2018, cited from its abstract only

## History
- 2026-11-16 b11: created from the coverage study's follow-up
- 2026-11-18 x: attached both for and against measure-checker-on-a-panel; now one mixed attachment (owner ruling: mixed type)
