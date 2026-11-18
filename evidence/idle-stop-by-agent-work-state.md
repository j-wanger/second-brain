---
name: "Stop an idle sandbox by agent work state, not traffic"
kind: technique
attached_to:
  - {to: turn-end-is-not-work-end, as: technique}
---
Decide a sandbox is idle from the agent's work state (streaming, compaction, background subagents running) and a work lease, not channel traffic; stop it after 15 minutes of real inactivity and archive it after 60 stopped minutes.

## Sources
- sources/repos/pi-pod__pipod.md: gateway/activity.ts isWorkActive and the reaper's work_lease_until check; waiting on a model, dialog, network or detached build is not idle; unmeasured

## History
- 2026-11-18 b149: created from the pi pod repo study
