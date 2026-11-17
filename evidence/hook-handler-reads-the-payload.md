---
name: A shared hook handler trusts the payload, not the hook config
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
One hook handler serving several agents detects the calling agent from the payload, since agents call other agents' hook formats with their own payloads, and skips an identical repeat payload, since several configs can fire on one event.

## Sources
- sources/repos/GitGuardian__ggshield.md: hooks.py; repeats detected by a sha256 of the last stdin payload under a file lock; unmeasured

## History
- 2026-11-17 b94: created from the ggshield AI-hook repo note
