---
name: Share cross-session memory as widely as users expect it to carry
aliases: [memory scope, shared memory across threads]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: memory-recall-misses, role: primary}
relations: []
---
Decide how widely cross-session memory is shared by where users expect it to carry, such as across every chat thread on a platform, while each session keeps its own isolated workspace.

## Implementations
- sources/repos/cyrusagents__cyrus.md: one auto-memory folder per chat platform, shared by every thread; the first design kept memory per thread and was reworked on user feedback (unmeasured)
- sources/repos/tanjalshukla__HedwigCLI.md: oversight preferences are scoped per repo and session, never per developer, citing a SWE-chat result that a developer's style is unstable across sessions (unmeasured here)
- bound: sources/repos/githubnext__gh-cao.md: in a Git-backed shared memory design, anyone with read access to the repository can read other paths and history; folders, sparse checkout and orphan branches are not access control, so stores split by disclosure group (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: Claude Code keeps a team memory folder that teammates' sessions also write apart from personal memory; only the user promotes an entry to team, and consolidation deletes teammates' entries only when contradicted or superseded (unmeasured)

## History
- 2026-11-17 f-b121: created from the Cyrus repo study (verifier b121, log 16859: no idea stated how widely memory should be shared, so the outcome is new, not a technique of memory-can-raise-task-outcomes); the technique shared-memory-per-platform is folded in
- 2026-11-18 b158: HedwigCLI scoping line added; statement unchanged
- 2026-11-23 b181: bound line from the gh-cao repo study (a single Git store shares memory with every repository reader); statement unchanged
- 2026-11-24 b182: refined with the Claude Code system-prompts archive; statement unchanged
