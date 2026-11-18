---
name: A run cut off mid-mutation ends as outcome unknown, not failed
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
If a run dies after an approved mutation may have started but before its result persisted, end it as outcome unknown, telling the user to verify before retrying, not as failed or cancelled; never retry it generically.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/executeInAppAgentRun.ts, OUTCOME_UNKNOWN; a plain cancelled state would read as nothing happened (unmeasured)
- sources/repos/rsi-gear__gear.md: resume inspects existing submissions first; an unknown submission outcome is not an unsubmitted operation; unmeasured

## History
- 2026-11-18 b138: created from the langfuse repo study; interrupted-tool-call-outcome-unknown closes the call as failed with an unknown-outcome text for the model, this one gives the run its own state and refuses to label it failed
- 2026-11-18 b153: Sources line from the Gear repo study; statement unchanged
