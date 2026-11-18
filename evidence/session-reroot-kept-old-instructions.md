---
name: Moving a session into another repo kept the old repo's instructions
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Three headless agent sessions launched in one repo and moved into another still held the launch repo's root AGENTS.md and memory index, with nothing from the new repo, so the agent must read the new root files itself.

## Sources
- sources/repos/max-sixty__worktrunk.md: skills/wt-switch-create/rationale.md; Claude Code 2.1.296, verified 2026-10-10; one version, three sessions

## History
- 2026-11-18 b139: created from the Worktrunk repo study
