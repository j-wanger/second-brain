---
name: Tell the setup agent to quiet installs and tail noisy builds
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Instruct the agent to use quiet flags and no color on installs, and to pipe noisy builds through tail -n 30, or the tool's own tail option, keeping the exit code.

## Sources
- sources/repos/SWE-rebench__SWE-rebench-V2.md: prompts/installer/agent.j2 (unmeasured); a plain pipe into tail can hide the exit code, as stale-test-command-ran-nothing records

## History
- 2026-11-17 b104: created from the SWE-rebench V2 repo study
