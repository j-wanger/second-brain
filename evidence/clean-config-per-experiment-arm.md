---
name: Run each experiment arm under a clean agent config
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Run each agent experiment arm under its own config directory with no hooks, instruction file, skills or memory, scrub the parent session's environment variables, and run hidden acceptance tests for every earlier checkpoint from outside the workspace.

## Sources
- sources/repos/godagoo__slopcheck-deslop.md: experiment/harness.ts armEnv and the acceptance loop; read, not run

## History
- 2026-11-17 b128: created from the slopcheck repo study
