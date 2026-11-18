---
name: Nudge the agent once to update its state note just before context rolls over
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When context usage enters a band of min(32,000 tokens, 10% of usable) below the rollover line, steer one message telling the agent to update its current-state note (goal, progress, decisions, next steps); once per window, never on a run-ending turn.

## Sources
- notes/items/gh-fitchmultz-pi-posthorse.md: Posthorse src/rollover.ts and src/reminders.ts

## History
- 2026-11-17 b75: created from Posthorse
- 2026-11-17 b125: Sources line added from the Posthorse repo study
- 2026-11-17 f-b125: verifier b125 (log 17395): Posthorse repo Sources line removed; the Posthorse note line already cites src/rollover.ts for this band
