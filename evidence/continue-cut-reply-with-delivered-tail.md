---
name: Continue a cut-off reply, giving the delivered tail as fixed context
kind: technique
attached_to:
  - {to: generation-unit-size-matters, as: technique}
---
When a reply stops at the output limit, request a continuation up to 3 times, each given the tail already delivered to the user as immutable context not to repeat; retry blank replies, then make a no-tools finalization request.

## Sources
- sources/repos/HKUDS__nanobot.md: agent/runner.py and utils/runtime.py; unmeasured

## History
- 2026-11-17 b94: created from the nanobot repo note
