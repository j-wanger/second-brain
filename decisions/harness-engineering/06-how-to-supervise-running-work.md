---
id: harness-engineering/6
theme: harness-engineering
question: How to supervise running work
status: proposed
ideas:
- check-a-setting-by-its-effect
- check-agent-config-in-code
- coordinate-for-agent-death
- descendant-holds-the-handle
- judge-liveness-by-process-identity
- no-silent-failure
- notify-owner-only-when-needed-or-ended
- remind-holder-of-stalled-work
- stall-detector-outside-the-loop
- third-party-marker-shows-start-only
- turn-end-is-not-work-end
---
**Default:** detect stalls from outside the loop they guard [[stall-detector-outside-the-loop]]; check pending work before closing a session [[turn-end-is-not-work-end]]; judge a process by pid plus start time [[judge-liveness-by-process-identity]] and ask which descendant holds its handles [[descendant-holds-the-handle]]. Check agent configuration in code [[check-agent-config-in-code]] and each setting by the behaviour it changes [[check-a-setting-by-its-effect]]. A marker another party sets shows only that its work started; code reports it, the agent judges completion [[third-party-marker-shows-start-only]]. Hold claims as expiring leases [[coordinate-for-agent-death]]. Push to the owner only when needed or ended [[notify-owner-only-when-needed-or-ended]].
**Why:** silence from a parked detector proves nothing; one plan mode advertised safety and blocked no writes [[approval-mode-did-not-block-writes]].
**Changes when:** the store names no condition that changes these defaults. Most rest on thin evidence; they hold because the failures they prevent are silent.

## History
- 2026-11-23: extracted verbatim from themes/harness-engineering.md section 6; ideas placed by the principles dry run (review/principles/)
