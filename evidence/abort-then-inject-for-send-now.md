---
name: To interrupt now, abort the run and recheck before injecting
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Where a steer lands only after the running tool finishes, make send-now abort the run first, poll for idle up to 10000 ms, recheck that the message was not cancelled meanwhile, then inject it.

## Sources
- sources/repos/Xpropel__Pi-Remote.md: extension/pi-remote-sync.ts (unmeasured)

## History
- 2026-11-17 b108: created from the Pi-Remote repo
