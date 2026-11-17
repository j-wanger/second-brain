---
name: Fail the run when the engine reports a lower effort than requested
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
Compare the requested reasoning effort with what the engine reports it ran at; a lower reported effort fails the run instead of being silently accepted, and an effort that cannot be observed is recorded as unverified.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: src/oah/engines/effort.py (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
