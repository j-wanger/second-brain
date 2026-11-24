---
repo: cyrusagents__cyrus
lens: removal
---
## Items

### instance: Dropped a procedure-based agent session architecture (procedure analyzer, subroutine sequencing, validation loop) for SKILL.md skills plus a Stop hook; the only stated reason is that procedures were "rigid" (unmeasured) (the case to avoid)
file: `CHANGELOG.internal.md`
> - Replaced rigid procedure-based agent session architecture with skills-based approach. Procedures (ProcedureAnalyzer, subroutine sequencing, validation loop) removed in favor of SKILL.md files delivered via Claude Agent SDK plugin (`cyrus-skills-plugin`).
file: `CHANGELOG.internal.md`
> Added Stop hook to `RunnerConfigBuilder` with `stop_hook_active` guard to ensure PRs/summaries are created before session ends.
