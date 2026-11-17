---
repo: javierbrea__eslint-plugin-boundaries
url: https://github.com/javierbrea/eslint-plugin-boundaries
commit: 90dfbe037a371e9b2d7be717a0c45ea82f2faf90
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, test/browser-e2e/CLAUDE.md, .agents/agents/coordinator.md, .agents/agents/architect.md, .agents/agents/architecture-reviewer.md, .agents/agents/coder.md, .agents/agents/reviewer.md, .agents/rules/agents-md.md, .agents/rules/eslint-rule-authoring.md, .agents/rules/mutation-testing.md, .agents/skills/write-plan/SKILL.md, .agents/skills/boundaries-architect/SKILL.md, .agents/skills/review-pr/SKILL.md, packages/eslint-plugin/eslint.config.mjs, .gitignore]
---
An ESLint plugin that enforces architectural import boundaries in JS/TS codebases; the repo carries a worked agent configuration (tiered AGENTS.md, path-scoped rules, skills and a coordinator/coder/reviewer subagent set) for developing itself.

## Items

### 1. technique: Per-file-type conventions live in rule files whose front-matter `paths` glob loads them only when the agent touches matching files; `.claude/rules` is a symlink to the shared `.agents/rules`.
file: `.agents/rules/eslint-rule-authoring.md`
> ---
> paths:
>   - "packages/eslint-plugin/src/Rules/**"
> ---
file: `.agents/rules/agents-md.md`
> - **A convention governing a nameable set of files** (a naming pattern, a layer's import rules, a test shape) → a `.agents/rules/*.md` with a `paths` glob. If the scope can be written as a glob it is a rule, not an `AGENTS.md` section — and a rule only loads for the files it governs.
file: `AGENTS.md`
> - **Per-file-type conventions** (TypeScript `type`/`interface` usage, unit-test structure, ESLint rule authoring, Nx `project.json` shape, changelog/versioning, docs authoring) live in `.agents/rules/` (symlinked as `.claude/rules/`) and load automatically when an agent touches a matching file.

### 2. idea: Agent instruction files are loaded into every future session, so each line must change what a future agent does; keep them free of rationale essays, status notes, restated code and emphasis words, and put each fact in one file.
file: `.agents/rules/agents-md.md`
> This covers every file that configures an agent: `AGENTS.md` (and the `CLAUDE.md` that loads it), rules, skills and subagent definitions. These files are loaded into the context of sessions that have not started yet, so a line only pays for itself if it changes what a **future** agent does — and every line added dilutes the ones already there.
file: `.agents/rules/agents-md.md`
> - **It is not a status report.** Nothing about what exists "today", what is not scaffolded yet, or what is still pending. Such notes go stale silently and keep reading as normative. Write only what stays true after the next refactor.
file: `.agents/rules/agents-md.md`
> - **It uses a plain register.** State the rule and, when it is not obvious, its reason. No `CRITICAL`, `MUST ALWAYS` or "this is a mandatory requirement": emphasis on some rules makes the rest read as optional.
file: `.agents/rules/agents-md.md`
> - **It changes by rewriting.** Rewrite the affected section rather than appending a caveat to it — growth by accretion is what turns these files into ADRs.

### 3. technique: A coordinator subagent gets no Write/Edit tools and may spawn only named subagents; implementation goes to a sonnet `coder`, review to read-only opus reviewers, each brief self-contained because the coder shares no context.
file: `.agents/agents/coordinator.md`
> model: opus
> tools: Agent(coder, reviewer, architect, architecture-reviewer), Read, Bash, Grep, Glob
file: `.agents/agents/coordinator.md`
> 4. After approval, delegate each task to the `coder` subagent with a self-contained brief. Assume the coder shares none of your context and sees only what you pass, so include: the exact files and symbols involved, the interfaces the change crosses, the architect's placement decision, the relevant findings from research, and any constraints. Do not assume the coder can see earlier tasks, the plan, or this conversation.
file: `.agents/agents/coder.md`
> model: sonnet
> tools: Read, Write, Edit, Grep, Glob, Bash
file: `.agents/rules/agents-md.md`
> - The body never contradicts the front matter: an agent that "never edits" gets no `Write` or `Edit`.

### 4. instance: PR review splits into three perspectives (functional vs issue, correctness, architecture) run as parallel subagents, then dedups, drops low-confidence findings, previews to a human and posts only as COMMENT, never a verdict (unmeasured).
file: `.agents/skills/review-pr/SKILL.md`
> Run steps 6 and 7 **in parallel, in a single message** — they are independent.
file: `.agents/skills/review-pr/SKILL.md`
>    - Drop speculative or low-confidence findings — do not report a "maybe" as a finding.
file: `.agents/skills/review-pr/SKILL.md`
>    - `pull_request_review_write` with `method: submit_pending` and **`event: COMMENT`** to submit. The review is always submitted as a comment — never `APPROVE`, never `REQUEST_CHANGES`; the human maintainer decides the verdict.
file: `.agents/agents/architecture-reviewer.md`
> 5. Report per point as compliant or non-compliant, each with the specific file(s) and the exact rule violated, naming the `AGENTS.md` section or `eslint.config.mjs` policy. If everything checks out, say so plainly rather than manufacturing a concern.

### 5. instance: Multi-session work uses a git-ignored plan (index plus self-contained phase files); every phase starts by re-reading sources and rewriting the plan, previewed for approval, so the next phase starts from a plan that is true (unmeasured).
file: `.agents/skills/write-plan/SKILL.md`
> Written so that an agent can implement the phase with no other context than this file, the index, `00-shared.md` and the repository's own agent files. It holds:
file: `.agents/skills/write-plan/SKILL.md`
> The first task of every phase is to bring the plan up to date, because what earlier phases found changes what later ones must do:
file: `.agents/skills/write-plan/SKILL.md`
> - A status line with the date and what is merged, open or pending. It is rewritten at every update, never appended to.
file: `.agents/skills/write-plan/SKILL.md`
> - Decisions already taken, numbered, each in one sentence with a link to where it was taken (RFC, issue, review). A session does not reopen them.

### 6. instance: Where a constraint is enforced by a linter config, agents are told to read the config as ground truth rather than trust prose paraphrases of it (unmeasured).
file: `AGENTS.md`
> - **A project's own `eslint.config.*` is ground truth over prose** wherever this repo lint-enforces its own layering (it dogfoods `eslint-plugin-boundaries` on itself) — read the config for the exact policy in force rather than trusting a paraphrase.
file: `.agents/rules/agents-md.md`
> - **It does not restate the code.** Point at a folder or file instead of listing its contents, exports or rules, and let the agent read it. For lint, state the intent in one line and point at the `eslint.config.*` that enforces it.

### 7. instance: For bulk codebase analysis the skill tells the agent to delegate raw grep extraction to a subagent that returns only an aggregated folder-to-folder edge list, keeping raw output out of the main context (unmeasured).
file: `.agents/skills/boundaries-architect/SKILL.md`
>    - For a large or unfamiliar codebase, delegate this extraction to a subagent (`Agent`, `general-purpose`) so raw grep/file output doesn't fill your context — ask it to return an aggregated folder-to-folder edge list plus notable violations, not raw file contents.
file: `.agents/skills/boundaries-architect/SKILL.md`
>    - Resolve each relative specifier to the folder it lands in, and aggregate to **folder → folder** edges (not file → file — too noisy).
