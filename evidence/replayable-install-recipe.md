---
name: Keep only the setup commands that succeeded and were needed
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Let an environment-setup agent explore freely, then have it emit an install recipe holding only commands that were necessary and succeeded, leaving out failed or later replaced ones, so the recipe can be replayed.

## Sources
- sources/repos/SWE-rebench__SWE-rebench-V2.md: prompts/installer/agent.j2; the agent sees command output cut to 64 lines of 500 characters

## History
- 2026-11-17 b104: created from the SWE-rebench V2 repo study
