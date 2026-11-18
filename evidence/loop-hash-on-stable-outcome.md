---
name: Hash a command's stable outcome for loop detection
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
For no-progress detection, hash a command's stable outcome (status, exit code, timed-out flag, output) and ignore volatile metadata such as duration, PID, session ID and working directory.

## Sources
- sources/repos/openclaw__openclaw.md: docs/tools/loop-detection.md (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
