---
name: Drop tools the environment cannot support when the server starts
kind: technique
attached_to:
  - {to: consolidate-tools-by-task, as: technique}
---
At tool-server start, remove tools the licence or runtime cannot support, such as browser sign-in inside a container, and let a config list disable every tool outside an always-enabled core.

## Sources
- sources/repos/codescene-oss__codescene-mcp-server.md: router setup removes routes at start (unmeasured)

## History
- 2026-11-17 b119: created from the codescene-mcp-server repo study
- 2026-11-23 b180: unreachable-browser-tools-looped-misdiagnosis (evidence+) attached from Cyrus (removal lens); statement unchanged
