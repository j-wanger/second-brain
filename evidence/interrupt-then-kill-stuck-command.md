---
name: Interrupt a stuck shell command, then kill it as a background job
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When a command in a persistent agent shell times out, send an interrupt; if the shell still does not return, suspend the command with Ctrl-Z and kill -9 the background job, so the session stays usable.

## Sources
- sources/repos/SWE-agent__SWE-ReX.md: runtime/local.py interrupt fallback (unmeasured)

## History
- 2026-11-17 b104: created from the SWE-ReX repo study
