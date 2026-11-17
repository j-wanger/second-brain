---
repo: nrwl__nx
url: https://github.com/nrwl/nx
commit: 7540a13e4be018852661d404cc36636d6dbd91f3
studied: 2026-11-16
files_read: [AGENTS.md, CLAUDE.md, opencode.json, packages/nx/src/config/nx-json.ts, packages/nx/src/tasks-runner/run-command.ts, packages/nx/generators.json]
---
Nx is a monorepo build system; this checkout is a partial tree (packages/nx and packages/js only, without the AI-agent setup and migrate sources), so only its agent instruction files and config types bear on agents.

## Items

### 1. instance: The agent instruction file picks a working mode from the request's verbs: analysis verbs or ambiguity get a posted plan first, action verbs get immediate implementation with a bounded fix-and-retest loop of 3 more tries (unmeasured).
file: `CLAUDE.md`
> ### Plan-First Mode (Default)
file: `CLAUDE.md`
> - "fix", "implement", "solve", "build", "create", "update", or "add"
file: `CLAUDE.md`
> 5. If the tests, are not passing, please fix the issues and continue doing this up to 3 more times until the tests pass

### 2. instance: A tool vendor owns a marked block inside the user's agent instruction file and rewrites it on update, and the CLI tells the user when that agent configuration is stale (unmeasured).
file: `CLAUDE.md`
> <!-- nx configuration start-->
> <!-- Leave the start & end comments to automatically receive updates. -->
file: `packages/nx/src/tasks-runner/run-command.ts`
>         'Your AI agent configuration is outdated. Run "nx configure-ai-agents" to update.'

### 3. instance: Detailed rules live in a separate file that is not auto-loaded; the always-loaded instruction file keeps a short summary plus a MANDATORY pointer to read it before acting (unmeasured).
file: `CLAUDE.md`
> **MANDATORY**: the paragraph above is orientation, not the rule set. The full rules live in
> `.claude/agents/comment-analyzer.md` — read it before writing or editing a comment, before adding a `TODO` or
> `@deprecated` marker, and before changing what counts as a comment defect. That file is authoritative for writing
> comments as well as for reviewing them, and it is not loaded automatically, so you must open it.

### 4. instance: Dependency migrations can be handed to a coding agent, with per-migration commits, agent review of generator-only changes, and a final lint/build/unit-test check on touched projects, all on by default (unmeasured).
file: `packages/nx/src/config/nx-json.ts`
>    * Default for the agentic flow used by `nx migrate --run-migrations`.
file: `packages/nx/src/config/nx-json.ts`
>   /**
>    * Whether a migrate run an AI agent drives ends with a final check, where the
>    * agent makes sure the projects the run touched still lint, build, and pass
>    * their unit tests. Equivalent to the `--final-validation` flag. Defaults to
>    * `true`.
>    */
>   finalValidation?: boolean;
