---
repo: modem-dev__hunk
url: https://github.com/modem-dev/hunk
commit: 544bc4054632fc076e92da0b25b4765aab3b992b
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CHANGELOG.md, docs/agent-workflows.md, .agents/skills/hunk-review/SKILL.md, packages/hunk/skills/hunk-review/SKILL.md, scripts/generate/generate-skill.ts, packages/hunk/src/hunk-review/skillDocument.ts, packages/hunk/src/session/broker/projections.ts, packages/hunk/src/core/review/intents.ts, packages/hunk/src/session/agent/cliClient.ts]
---
Hunk is a terminal diff viewer for reviewing coding-agent changesets; agents drive a live review window through a `hunk session` CLI (via a local loopback daemon) to navigate, highlight and leave inline notes for a human.

## Items

### 1. technique: Agent skill file is rendered from the typed CLI command specs and error table; a CI test fails when the checked-in SKILL.md drifts from the renderer
file: `packages/hunk/src/hunk-review/skillDocument.ts`
>  * The command reference blocks and the "Common errors" section are derived from
>  * `agentSurface.ts` and `agentErrors.ts` so the skill can never disagree with the parser or the
>  * messages the CLI actually throws. The narrative prose lives here as authored strings, next to
>  * the specs it explains. Regenerate with `bun run generate:skill`; never hand-edit the output —
>  * `skillDocument.test.ts` fails CI when the checked-in file drifts from this renderer.

### 2. technique: Installed skill is a pointer stub telling the agent to load version-matched instructions from the installed binary (`hunk skill show`), so copied skills cannot go stale
file: `scripts/generate/generate-skill.ts`
>  * holds a pointer stub for each bundled skill, so `npx skills add modem-dev/hunk` installs a
>  * pointer that defers to the installed CLI instead of a copy that goes stale; the skillPointer
file: `.agents/skills/hunk-review/SKILL.md`
> This file is a pointer. The instructions live in the installed `hunk` CLI so they always match its version.

### 3. technique: Review query returns file/hunk structure by default and strips raw patch text unless the agent passes `--include-patch`, keeping diffs out of agent context until needed
file: `packages/hunk/src/session/broker/projections.ts`
> /** Serialize one review-export file while keeping raw patch text opt-in for callers. */
file: `packages/hunk/skills/hunk-review/SKILL.md`
> Start with `hunk session review --json` to understand the file/hunk structure without inflating agent context, then use `--include-patch` only for the files you truly need to read in raw diff form.

### 4. technique: Agent comment batches are planned against one state snapshot and either throw before publishing or commit whole, so a bad batch leaves no partial edits
file: `packages/hunk/src/core/review/intents.ts`
>  * Planning happens against one snapshot and either throws before anything is published
>  * or produces the whole batch, so a rejected intent leaves no partial change behind.
file: `packages/hunk/skills/hunk-review/SKILL.md`
> - `comment apply` reads a JSON batch from stdin and validates the full batch before mutating the live session

### 5. instance: Agent and human annotations are kept as separate classes: agent notes start hidden until the user opts in, and agents cannot create or edit human notes (unmeasured)
file: `docs/agent-workflows.md`
> Agents can remove or bulk-clear human notes for cleanup, but cannot create or edit them through the session CLI.
file: `packages/hunk/skills/hunk-review/SKILL.md`
> - Agent notes start hidden: the user sees them only after pressing `a` or setting `agent_notes = true`.

### 6. instance: The agent's role in review is narration for a human: steer the viewer, comment selectively on what the human would miss (unmeasured)
file: `packages/hunk/skills/hunk-review/SKILL.md`
> Your role is to narrate: steer the user's view to what matters and leave comments that explain what they're looking at.
file: `packages/hunk/skills/hunk-review/SKILL.md`
> - Don't comment on every hunk -- highlight what the user wouldn't spot themselves
