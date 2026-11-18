---
name: Write tools record intents; a trusted service applies them after the run succeeds
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
Agent write tools only record what the agent intends; a trusted service applies the recorded actions after the run has finished and is known good, one at a time, never reapplying an applied one, so retries resume safely.

## Sources
- sources/repos/mozilla__bugbug.md: Hackbot docs/hackbot/actions.md and actions_applier.py; the applier skips runs whose status is not succeeded; unmeasured

## History
- 2026-11-18 b143: created from the bugbug repo study (Hackbot recorded actions)
