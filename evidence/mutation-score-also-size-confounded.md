---
name: Mutation score also tracks real faults weakly once size is fixed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence-}
---
A follow-up found mutation score also correlates only weakly with real faults once suite size is controlled, yet suites picked by mutation score still found more real faults than random suites of the same size.

## Sources
- notes/items/doi-org-10-1145-2568225-2568271.md: Papadakis et al., ICSE 2018, cited from its abstract only

## History
- 2026-11-16 b11: created from the coverage study's follow-up
