---
repo: javierbrea__eslint-plugin-boundaries
url: https://github.com/javierbrea/eslint-plugin-boundaries
commit: 90dfbe037a371e9b2d7be717a0c45ea82f2faf90
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, test/browser-e2e/CLAUDE.md, .agents/agents/coordinator.md, .agents/agents/architect.md, .agents/agents/architecture-reviewer.md, .agents/agents/coder.md, .agents/agents/reviewer.md, .agents/rules/agents-md.md, .agents/rules/eslint-rule-authoring.md, .agents/rules/mutation-testing.md, .agents/skills/write-plan/SKILL.md, .agents/skills/boundaries-architect/SKILL.md, .agents/skills/review-pr/SKILL.md, packages/eslint-plugin/eslint.config.mjs, .gitignore, docs/contributing-workflow.md, .agents/skills/create-architectural-decision-record/SKILL.md, .agents/skills/create-issue/SKILL.md, .agents/skills/create-pr/SKILL.md, .agents/skills/documentation-writer/SKILL.md, .agents/skills/release/SKILL.md, .agents/skills/repo-architecture/SKILL.md, .agents/skills/unit-testing/SKILL.md, .agents/skills/writing-style/SKILL.md, .agents/rules/browser-code.md, .agents/rules/changelog-and-versioning.md, .agents/rules/docs-authoring.md, .agents/rules/nx-project-config.md, .agents/rules/social-card.md, .agents/rules/sonar.md, .agents/rules/typescript-conventions.md, .agents/rules/unit-testing.md, packages/config/AGENTS.md, packages/elements/AGENTS.md, packages/eslint-plugin/AGENTS.md, packages/policies/AGENTS.md, packages/website/AGENTS.md, test/browser-e2e/AGENTS.md, examples/typescript/AGENTS.md, .github/workflows/build.yml]
deepened: 2026-11-16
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

### 8. technique: Agent plan files may live on integration branches only; a CI step fails any push or PR into release or master while files under `.agents/plans` are still tracked.
file: `.github/workflows/build.yml`
>       # NOTE: Plans are shared only on integration branches, and removed before they merge into release (write-plan skill)
>       - name: Check that no plan is committed
>         if: github.event_name == 'push' || github.base_ref == 'release' || github.base_ref == 'master' || startsWith(github.base_ref, 'release-v')
file: `.github/workflows/build.yml`
>           if [ -n "$(git ls-files .agents/plans)" ]; then
>             echo "Remove these files before merging into $TARGET_BRANCH:"
>             git ls-files .agents/plans
>             exit 1
>           fi

### 9. instance: Skills treat authentication or authorization errors as terminal: stop with no retry loops or alternative shell flows, and return the computed artifact (PR title and body, issue drafts) so a human can file it by hand (unmeasured).
file: `.agents/skills/create-pr/SKILL.md`
> - Never enter retry loops with shell commands when authorization or authentication failures are detected.
> - Treat errors such as `401`, `403`, `Bad credentials`, `Requires authentication`, `Resource not accessible by integration`, `permission denied`, or `not authorized` as terminal for the current automation attempt.
> - On such failures, stop automation immediately and inform the user that authorization is required.
> - Always include the computed PR title and full PR description in the response so the user can copy and paste them manually.
file: `.agents/skills/create-issue/SKILL.md`
> Treat an authentication or authorization error as terminal: stop, report it, and include the drafted titles and bodies in the response so that they can be filed by hand.

### 10. instance: A multi-phase release skill stops at the end of each phase until a human reports the out-of-band merge, and requires a preview plus explicit confirmation in the same phase before every commit, push, PR, tag, release, comment or branch deletion (unmeasured).
file: `.agents/skills/release/SKILL.md`
> The release spans four phases. The first three depend on merges made outside this skill: start at the phase the repository state is in, and stop at the end of each phase until the maintainer says the next merge happened. The fourth closes the release once it is published.
file: `.agents/skills/release/SKILL.md`
> - Never commit, push, open a PR, tag, create a release, post a comment or delete a branch without showing a preview and obtaining explicit confirmation in the same phase.
file: `.agents/skills/release/SKILL.md`
> 4. **Apply the changes.** Create the branch and make the changes `CONTRIBUTING.md` lists for the preparation. Run `pnpm nx version website <version>` only when the website takes a new version. Show the resulting `git status`, the real `git diff --stat` (excluding `versioned_docs/` content from the detailed diff) and the versions that changed, then ask for explicit confirmation again before committing and pushing: the preview could not include the output of `pnpm nx version website`.

### 11. instance: Under a 100% coverage gate the agent may not delete or alter production code to close a gap; it must present evidence and get user confirmation, and any coverage ignore needs a written justification (unmeasured).
file: `.agents/skills/unit-testing/SKILL.md`
> 4. **Prefer adding tests over suppressing coverage.**
> 5. If uncovered logic appears obsolete, **do not change production code** — present evidence and request user confirmation first.
file: `.agents/rules/unit-testing.md`
> The `jest.config.js` of `packages/elements`, `packages/config`, `packages/policies` and `packages/eslint-plugin` sets `coverageThreshold.global` to 100% (branches, functions, lines, statements); a drop below fails the build. Prefer adding tests over suppressing coverage. See the `unit-testing` skill for the workflow to close remaining coverage gaps and for the `istanbul ignore` rules covering genuinely unreachable branches.
file: `.agents/rules/unit-testing.md`
> | Removing production code to fix coverage | Present evidence and ask the user first |
file: `.agents/skills/unit-testing/SKILL.md`
> 1. **Always include a justification** after the `--` separator.
