---
repo: modem-dev__hunk
url: https://github.com/modem-dev/hunk
commit: 544bc4054632fc076e92da0b25b4765aab3b992b
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CHANGELOG.md, docs/agent-workflows.md, .agents/skills/hunk-review/SKILL.md, packages/hunk/skills/hunk-review/SKILL.md, scripts/generate/generate-skill.ts, packages/hunk/src/hunk-review/skillDocument.ts, packages/hunk/src/session/broker/projections.ts, packages/hunk/src/core/review/intents.ts, packages/hunk/src/session/agent/cliClient.ts, CLAUDE.md, examples/9-agent-markup-notes/README.md, examples/3-agent-review-demo/README.md, packages/hunk/src/session/agent/errors.ts, packages/hunk/src/session/agent/surface.ts, packages/hunk/src/session/agent/commands.ts, packages/hunk/src/ui/lib/stml/guide.ts, packages/hunk/src/ui/lib/stml/cli.ts, packages/hunk/src/session/reviewProtocol.ts, packages/hunk/src/core/liveComments.ts, packages/hunk/src/ui/components/chrome/AgentSkillDialog.tsx, packages/hunk/skills/hunk-extensions/SKILL.md, docs/extension-system-exploration.md, docs/browser-review-seam-audit.md, docs/watch-benchmark-final.md, packages/session-broker-core/src/budgets.ts]
deepened: 2026-11-16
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

### 7. technique: Every agent-facing error is paired with a remedy in one table; the build-mismatch error returns structured facts and a `recommendedAction` under `--json`, and its remedy tells the agent to ask the user before restarting the daemon
file: `packages/hunk/src/session/agent/errors.ts`
> /**
>  * Structured facts behind `daemon-build-mismatch`, returned verbatim under `--json` so an agent
>  * can decide (and ask) before restarting anything.
>  */
file: `packages/hunk/src/session/agent/errors.ts`
> /** One skill-documented error: the quoted message (or prefix) plus the remedy agents should try. */
file: `packages/hunk/src/session/agent/errors.ts`
>       "a `daemon-build-mismatch` (the `--json` error carries `daemon`, `cli`, `attachedSessions`, and `recommendedAction`). Tell the user which build is newer and how many windows are attached, then **ask** before running `hunk daemon restart --yes`; never restart unprompted. After the restart, windows that failed to register attach on their own, so re-run `hunk session list` instead of relaunching anything. When `recommendedAction` is `use-newer-hunk`, the daemon is the newer build: use that Hunk instead.",
file: `packages/hunk/src/session/agent/errors.ts`
>       "if Hunk is visibly running, localhost may be blocked by the agent sandbox; retry with network/sandbox escalation. Otherwise ask the user to open Hunk.",

### 8. technique: Agents author rich note markup from an on-demand guide kept terse because each read costs tokens; a test renders every guide snippet, a preview command renders at the live width, and bad markup degrades with render notes instead of failing
file: `packages/hunk/src/ui/lib/stml/guide.ts`
> // This is the canonical teaching artifact for agents writing markup notes.
> // It is loaded on demand (never embedded in a prompt), but agents pay its
> // token cost each time they read it, so it stays terse: the copy-paste
> // snippets carry the teaching and prose is kept to what a snippet can't say.
> // guide.test.ts lays out every ```stml fence at the reference width, so the
> // guide can never drift from what the renderer accepts.
file: `packages/hunk/src/ui/lib/stml/guide.ts`
> - Bad markup degrades instead of crashing and produces render notes
>   (in comment responses and on \`markup render\` stderr) — fix what they flag.
file: `packages/hunk/src/ui/lib/stml/cli.ts`
>       `${JSON.stringify({ width: input.width, lines: result.lines, notes: result.errors }, null, 2)}\n`,

### 9. technique: Every review action on the wire carries an actor tag whose kind is terminal, browser or agent, added before any policy reads it, so later attribution and selection policy change behaviour rather than the schema
file: `packages/hunk/src/session/reviewProtocol.ts`
> export type HunkReviewActorKindV1 = "terminal" | "browser" | "agent";
file: `packages/hunk/src/session/reviewProtocol.ts`
>  * Carried from the protocol's first version and interpreted by nothing yet, which is the
>  * point: with a terminal, a browser, and agents attached to one review, the questions
>  * "whose selection is this?" and "who authored this note?" need an answer, and the
>  * answer needs a field before it needs a policy (`docs/browser-review-seam-audit.md`,

### 10. instance: A plugin API is designed for coding agents as its main authors, shipping an authoring skill that maps touchpoints and points to sources of truth rather than giving a recipe (unmeasured)
file: `docs/extension-system-exploration.md`
> The pi lesson is that a small, well-chosen API surface plus "coding agents make
> writing plugins cheap" yields an ecosystem: most pi extensions are clearly
> agent-written from a README and an afternoon.
file: `packages/hunk/skills/hunk-extensions/SKILL.md`
> This skill is a map of the touchpoints, not a recipe. Decide what to build from
> the user's request; use the table below to find the call, then read the linked
> material before writing code.
