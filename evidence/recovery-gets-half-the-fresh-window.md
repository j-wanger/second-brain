---
name: Give the recovery record and kept tail half of the fresh window
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
After a rollover, the recovery record and the kept recent tail share half the fresh window left after system prompt, guidance, tools, pending input and a 1,000-token margin; the other half stays free for continued work.

## Sources
- sources/repos/fitchmultz__pi-posthorse.md: src/budget.ts and src/contracts.ts, PAGE_MARGIN_TOKENS (unmeasured)

## History
- 2026-11-17 b125: created from the Posthorse repo study
