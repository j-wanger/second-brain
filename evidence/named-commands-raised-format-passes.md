---
name: Naming the check commands in the instruction file raised CI format passes
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Naming format and check commands plus one AGENTS.md line raised CI format-check passes from 5/16 to 12/16 (p = 0.016); a pinned formatter on PATH but not named reached 7/16.

## Sources
- sources/repos/intel__dokimi.md: docs/preparing-a-repository-evidence.md; one model for this row, one Claude Code version, small samples

## History
- 2026-11-17 b132: created from the dokimi repository
- 2026-11-19 b169: moved from keep-loaded-context-small to build-on-what-the-workspace-holds (consolidation): telling the agent the workspace commands vs leaving it to find them
