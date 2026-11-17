---
name: Give the reviewer a deterministic list of how a change weakened its checks
status: dropped
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Give a reviewer, human or agent, a deterministic list of ways a change weakened the checks that judge it (skipped tests, dropped assertions, relaxed CI steps), with no model calls.

## Sources
- notes/items/gh-mykytastel-repopilot.md: RepoPilot's reviewer (unmeasured); its signal precision is the finding weakening-detector-low-precision

## History
- 2026-11-16 f-b46: created (verifier b46, log 6703): moved off green-steps-or-the-agent-cheats; a specific way to keep the check-maker from passing its own weakened checks
- 2026-11-16 f-fix-b47: dropped (verifier fix-b47, log 7614): an instance moved into evidence to save room; held only in the log, as for the Cyrus instance at log 7595
