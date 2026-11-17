---
repo: microsoft__lage
url: https://github.com/microsoft/lage
commit: da6f8882d3a9130f4a578d2cf082d2d28da7f909
studied: 2026-11-16
files_read: [README.md, AGENTS.md, llms.txt, .agents/skills/beachball-change-file/SKILL.md, .agents/skills/dependency-updates/SKILL.md]
---
A task runner for JavaScript/TypeScript monorepos. Its agent angle is limited to its agent-facing files: an AGENTS.md and two repo skills.

## Items

### 1. instance: agent instructions scale verification effort to the kind of change and require the agent to report which checks it skipped (unmeasured)
file: `AGENTS.md`
> When completing more complex production-code changes, run `yarn ci` from the root for complete build/test/lint verification. For test-only changes, run focused tests in the affected package instead of full CI. For comment-only changes, format the touched files without running CI. Honor explicit requests not to run tests, CI, or typechecking, and report which checks were skipped.

### 2. instance: a skill replaces an interactive CLI prompt with a hand-written structured file, then validates it with the tool's own check, and reserves high-impact choices for the user (unmeasured)
file: `.agents/skills/beachball-change-file/SKILL.md`
> Beachball normally uses a CLI with an interactive prompt to create change files, but they can also be created manually using the standardized JSON format detailed below.
file: `.agents/skills/beachball-change-file/SKILL.md`
> Run `git add <changeDir>`, then re-run `yarn checkchange` to verify.
file: `.agents/skills/beachball-change-file/SKILL.md`
> - `email`: User's email from `git config user.email`, or `"email not defined"` if not available. Do NOT invent an email.
file: `.agents/skills/beachball-change-file/SKILL.md`
> - `"major"`: Breaking changes to exported APIs (removals or breaking signature changes), critical dependency updates, or behavior changes that might be breaking for the consumer. You MUST confirm with the user before choosing `"major"`.

### 3. instance: a dependency-update skill tells the agent to check remote alerts against local state and teaches judgment through scenario/decision pairs (unmeasured)
file: `.agents/skills/dependency-updates/SKILL.md`
> Classify each alert as vulnerable locally, fixed locally, removed from the local tree, quarantined, or lacking a published fix. An open GitHub alert does not prove that the local branch is still vulnerable. Conversely, an unused vulnerable dependency is not fixed merely because its execution path is disabled.
file: `.agents/skills/dependency-updates/SKILL.md`
> - **Scenario:** A transitive security fix requires a new major version, but a newer parent release already supports it. **Decision:** Upgrade the parent rather than force an unsupported transitive version through a resolution; validate the affected integration.
