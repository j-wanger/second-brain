---
name: Holding a tool call open for a whole drive hit the client's 60-second timeout
kind: finding
attached_to:
  - {to: timeout-as-normal-result, as: evidence+}
---
A tool call held open for a whole delegated drive was cut off by the client's 60-second timeout on nearly every drive: the agent got no run id, the drive kept spending, and a retry paid for a second drive.

## Sources
- sources/repos/reticlehq__reticle.md: CHANGELOG; "nearly every" is the authors' wording, no count; the call now waits up to 45 s by default (at most 240) and returns the result or a run id and status (the case to avoid)

## History
- 2026-11-23 b180: created from the Reticle repo study (removal lens, note item 52)
