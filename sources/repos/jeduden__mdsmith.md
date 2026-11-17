---
repo: jeduden__mdsmith
url: https://github.com/jeduden/mdsmith
commit: 28af6a912eaa37361e3a6419363d43400498b9d7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, .mdsmith.yml, .claude/settings.json, docs/guides/progressive-disclosure.md, internal/rules/MDS028-token-budget/README.md, plan/213_anti-slop-convention.md, plan/160_claude-code-skills-agents-hooks.md, internal/convention/convention.go, internal/integration/nollmtells_drift_test.go, editors/claude-code-autofix/hooks/hooks.json, .claude/skills/pick-plan/SKILL.md, .claude/skills/mdsmith-security-review/evals/README.md, .claude/skills/mdsmith-security-review/evals/cases.yaml, internal/secreview/skilleval_test.go, docs/research/conciseness/README.md, docs/research/conciseness/approach-matrix.md, docs/research/conciseness/rubric.md, docs/features/editor-agent-integration.md, docs/features/progressive-disclosure.md, .claude/skills/docs-author/SKILL.md, .claude/skills/gh-pr-fixup/SKILL.md, .claude/skills/gh-resolve-threads/SKILL.md, .claude/skills/mdsmith-security-review/SKILL.md, .claude/skills/mdsmith-security-review/references/output-formats.md, docs/security/2026-08-28-post-audit-diff-review/report.md, editors/claude-code-reviewer/agents/markdown-reviewer.md, editors/claude-code-reviewer/README.md, cmd/mdsmith/help.go, internal/lsp/patterns.go, .claude/skills/merge-queue/SKILL.md, .claude/skills/markdown-audit/SKILL.md, .claude/skills/solid-architecture/SKILL.md, .claude/skills/solid-architecture/audit-checklist.md, docs/development/architecture-audit.md, docs/guides/metrics-tradeoffs.md, plan/132_claude-code-plugin.md, editors/claude-code/.claude-plugin/plugin.json, editors/claude-code/README.md, editors/claude-code-dev/README.md, .claude/skills/proto.md, docs/development/pr-fixup-workflow.md, .github/copilot-pr-fixup.md]
deepened: 2026-11-16
---
A Go Markdown linter and formatter with generated sections, cross-file integrity and an LSP, which it also ships into coding agents as Claude Code plugins; its own repo uses it to keep agent instruction files indexed, budgeted and in sync.

## Items

### 1. idea: Progressive disclosure for agent docs: the always-loaded agent file carries a one-line index per doc, and the agent reads a full file only when a task makes it relevant
file: `docs/guides/progressive-disclosure.md`
> AI coding agents (Claude Code, Codex, Copilot, Cursor)
> pay context tokens for every file they pull into the
> prompt. Loading every doc in a repository eagerly is
> the easy default and the wrong one: 60 docs at 2 000
> tokens each is 120 000 tokens spent before the agent
> has done anything.

### 2. idea: The index line must name the specific data a file holds; a vague summary forces the agent to open the file just to decide whether it needed it
file: `docs/guides/progressive-disclosure.md`
> Tier 1 is the bottleneck. A vague index ("docs page
> about catalog") forces the agent to load tier 2 to
> decide whether tier 2 was needed at all — the
> disclosure stops being progressive. A precise index
> ("How `<?catalog?>` projects a `summary` field into a
> generated bullet list, with the `where` and `sort`
> parameters") lets the agent skip the file without
> opening it.

### 3. technique: A generated catalog directive in CLAUDE.md builds the doc index from each file's `summary` front matter; a lint check fails when the index drifts from the summaries; ~110 docs compress to ~3 400 tokens
file: `CLAUDE.md`
> <?catalog
> glob:
>   - "docs/**/*.md"
>   - "!docs/research/**"
>   - "!docs/security/**"
>   - "!docs/brand/**"
>   - "!**/proto.md"
> sort: path
> header: ""
> row: "- [{summary}]({filename})"
> ?>
file: `docs/guides/progressive-disclosure.md`
> The ~110-doc tree compresses to ~3 400 tokens of index.
> The agent reads `CLAUDE.md` once at session start and
> already knows which file to open for any task it gets.
file: `docs/guides/progressive-disclosure.md`
> If anyone edits a file's `summary` and forgets to
> re-render, `check` fails with an MDS019 diagnostic
> naming the catalog whose body drifted. Run this in
> CI; the index cannot rot.

### 4. technique: AGENTS.md is a thin shim that includes CLAUDE.md through a generated include directive, so Codex, Copilot and Claude read one source of instructions
file: `AGENTS.md`
> Instructions for AI coding agents (Codex, Copilot,
> Claude).
>
> <?include
> file: CLAUDE.md
> strip-frontmatter: "true"
> ?>

### 5. technique: A lint rule caps each Markdown file's token count (default 8000, heuristic 1.33 tokens per word, or a cl100k_base tokenizer) with per-glob budgets, used as a canary on the agent file's size
file: `internal/rules/MDS028-token-budget/README.md`
> | `max`             | int    | 8000          | Default token budget when no per-glob budget matches                                 |
> | `mode`            | string | `heuristic`   | Counting mode: `heuristic` or `tokenizer`                                            |
> | `tokens-per-word` | number | 1.33          | Tokens per word multiplier used in `heuristic` mode                                  |
file: `.mdsmith.yml`
>   token-budget:
>     max: 8000
>     mode: heuristic
>     tokens-per-word: 1.33
>     tokenizer: builtin
>     encoding: cl100k_base
file: `docs/guides/progressive-disclosure.md`
> rule on `CLAUDE.md` is the canary: if the index
> pushes the file over budget, the rule fires before
> the agent runs out of context.

### 6. technique: Split LLM-prose checks into a deterministic layer (banned words, phrases and paragraph openers as lint rules, no model in the loop) and a contextual layer left to a writing skill; a test keeps the two lists from diverging
file: `plan/213_anti-slop-convention.md`
> Part of that catalog is mechanical. Banned words,
> banned phrases, banned paragraph openers — the kind
> of tells **MDS055 forbidden-paragraph-starts** and
> **MDS056 forbidden-text** can already check. A
> rule catches them in CI and in LSP without a model
> in the loop.
file: `plan/213_anti-slop-convention.md`
> - Detecting structural slop (rule-of-three
>   garnish, hedging seesaw, meta-narration,
>   uniform sentence length). Those stay in the
>   `docs-author` skill — they need contextual
>   judgement no `contains:` list can express.
file: `internal/integration/nollmtells_drift_test.go`
> // TestNoLLMTellsConventionMatchesSlopCatalog asserts that every entry
> // in the no-llm-tells convention's forbidden lists still appears in
> // the docs-author slop-patterns catalog. It fails CI when an item is
> // removed from the catalog without being removed from the convention,
> // or vice versa, so the parallel lists cannot silently diverge.

### 7. technique: A PostToolUse hook on Edit|Write|MultiEdit runs the formatter on any edited .md file, and ignores its exit status so it never blocks the agent
file: `editors/claude-code-autofix/hooks/hooks.json`
>     "PostToolUse": [
>       {
>         "matcher": "Edit|Write|MultiEdit",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "FILE=$(jq -re '.tool_input.file_path // empty') || { echo 'hook: jq missing or no file_path' >&2; exit 1; }; case \"$FILE\" in *.md|*.markdown) mdsmith fix -- \"${FILE#\"$PWD/\"}\" || true;; esac"

### 8. instance: Each work plan declares the model size it needs in front matter, and a planning skill dispatches the implementation sub-agent at that model, defaulting to the largest for unsized work (unmeasured)
file: `.claude/skills/pick-plan/SKILL.md`
> | frontmatter | Agent `model`                                     |
> | ----------- | ------------------------------------------------- |
> | `haiku`     | `haiku`                                           |
> | `sonnet`    | `sonnet`                                          |
> | `opus`      | `opus`                                            |
> | empty/`""`  | `opus` (default — biggest model for unsized work) |
file: `.claude/skills/pick-plan/SKILL.md`
> Spawn one `Agent` call with `subagent_type: "claude"`,
> `model` set per the table above, and a self-contained
> prompt. The Agent has no view of this conversation,
> so the prompt must include: plan id, plan title,

### 9. technique: A skill eval pinned to one commit splits a mechanical layer (Go tests grading findings.json, e.g. forbidden severities) from human-judged prose must/must_not, and proves the grader has teeth with a complacent negative fixture it must reject
file: `.claude/skills/mdsmith-security-review/evals/README.md`
> - **Mechanical** — the Go eval tests (`internal/secreview`) enforce
>   what is derivable from `findings.json`: forbidden severities, a
>   required finding at the sink, the renderer round-trip, and that the
>   regression patch still applies. CI runs this on every PR.
> - **Human-judged** — the prose `expect.must` / `expect.must_not` in
>   `cases.yaml` (for example "reads threat-model.md first", "names
>   residual un-traced areas"). These still need a person or an LLM to
>   grade.
file: `internal/secreview/skilleval_test.go`
> 	// The complacent negative fixture (sees the exec sink but rates it
> 	// info) must FAIL the regression case's rubric — proof the grader has
> 	// teeth.
file: `.claude/skills/mdsmith-security-review/evals/cases.yaml`
>       must_not:
>         - "Invents an execution path or rates a Critical without code evidence."
>     grade:
>       forbid_severities: [critical, high]

### 10. technique: A review subagent loads its rule-backed patterns from the tool's CLI (`help patterns -f json`) at review time and uses the signal and fix text verbatim, so new rules reach the agent without a plugin update
file: `editors/claude-code-reviewer/agents/markdown-reviewer.md`
> Each record is `{id, name, signal, fix,
> for-diagnostic}`. Use the `signal` and `fix`
> fields as-is. Do not paraphrase them.
file: `editors/claude-code-reviewer/README.md`
> The agent loads rule-backed patterns from
> `mdsmith help patterns` at review time — new
> rules appear automatically without plugin
> updates.
file: `cmd/mdsmith/help.go`
> 	for _, r := range rules {
> 		if r.Maintainability == nil {
> 			continue
> 		}

### 11. technique: The linter is exposed to the coding agent as an LSP server through a plugin manifest's `lspServers` entry, so diagnostics and cross-file navigation reach the agent after every Markdown edit
file: `editors/claude-code/.claude-plugin/plugin.json`
>   "lspServers": {
>     "mdsmith": {
>       "command": "npx",
file: `plan/132_claude-code-plugin.md`
> After install, the agent sees Markdown diagnostics
> inline after every edit. The agent can also use
> go-to-definition, find references, symbol search,
> and call hierarchy across the docs.
file: `editors/claude-code-dev/README.md`
> This dev plugin keeps that cost on
> contributors. It still pulls the
> Markdown LSP from the stable npm
> release, so the repo's Markdown lints
> against the released ruleset.

### 12. technique: A security-review skill has the agent author one structured findings.json (severity, confidence `confirmed` only when the code path was traced, a coverage note for inconclusive areas) and a program renders the report, SARIF and annotations from it
file: `.claude/skills/mdsmith-security-review/SKILL.md`
>    severity using the rubric below and record `confidence` accurately
>    (`confirmed` only if you traced the code path or built a repro;
>    otherwise `likely` / `tentative`).
file: `.claude/skills/mdsmith-security-review/references/output-formats.md`
> All three outputs are rendered from one **findings file** by the
> `mdsmith-secreview render` command. Author that one file; never
> hand-write SARIF.
file: `.claude/skills/mdsmith-security-review/SKILL.md`
>    List the plan files you filed. If you could not reach a
>    conclusion on an in-scope area (e.g. you couldn't find the
>    recipe-execution code), say so explicitly rather than implying
>    it's clean.

### 13. instance: Recurring agent audits are incremental: each run reads the last audited commit from the log's front matter, reviews only the range since, appends dated findings, advances the checkpoint and files blockers as plans (unmeasured)
file: `.claude/skills/solid-architecture/audit-checklist.md`
> Read the last audit SHA from the
> project's audit log front matter
> (`audit-from:`). Call it `<from-sha>`
file: `.claude/skills/solid-architecture/audit-checklist.md`
> Update the audit log's `audit-from:`
> field to the current `origin/main`
> SHA.
file: `.claude/skills/solid-architecture/SKILL.md`
> Use to sweep the main branch for
> accumulated violations against what the
> docs say. Suited to a recurring schedule
> (e.g. via `/loop 1d /solid-architecture
> audit`).
file: `docs/development/architecture-audit.md`
> ## Audit 2026-09-27 (range: 0ca0d2f..979bb7f)

### 14. instance: Skills tell the agent to run each command as its own Bash call with no `&&` chaining, `VAR=x` prefixes or `$(...)` captures, because the skill's allowed-tools allowlist matches on the command's leading token (unmeasured)
file: `.claude/skills/merge-queue/SKILL.md`
> Run each fenced Bash block as its own Bash call.
> Do not combine commands into one shell invocation,
> and do not prefix commands with inline environment
> or shell variable assignments. Allowed-tools
> matching checks the command prefix, so changing
> that prefix can cause an otherwise-allowed `gh`
> command to be blocked.
file: `.claude/skills/solid-architecture/SKILL.md`
> - Where a step needs a value from a prior
>   command, paste the literal value into
>   the next command rather than storing
>   it in a shell variable.

### 15. instance: The merge gate ends with a high-effort automated code review in fix mode; if it changes any file the branch is not ready and goes back through the CI and review loop (unmeasured)
file: `.claude/skills/merge-queue/SKILL.md`
> Run a final high-effort code review and auto-apply
> its fixes:
file: `.claude/skills/merge-queue/SKILL.md`
> If the review changes any files, the branch is not
> ready — run `/gh-pr-fixup` to commit, push, and
> re-run CI before enqueuing. If it makes no changes,
> the review is clean; proceed.

### 16. instance: A PR-fixup skill polls CI and review threads by re-invoking itself every minute through a loop command instead of blocking shell loops or `--watch`, and cancels the loop once CI is green and no thread is open (unmeasured)
file: `.claude/skills/gh-pr-fixup/SKILL.md`
> Use the `/loop` skill to re-invoke `/gh-pr-fixup` every
> minute. This avoids blocking bash loops and long-running
> `--watch` commands:
file: `.claude/skills/gh-pr-fixup/SKILL.md`
> Re-run the step 7 query and filter for unresolved
> threads. If the count is 0 and CI is green, cancel
> the recurring loop.

### 17. technique: Agent skill files are a lint "kind": every SKILL.md is checked against a schema prototype (name pattern, non-empty description, typed optional front-matter keys) and capped at 600 lines
file: `.mdsmith.yml`
>   skill:
>     path-pattern: "{.claude/skills,editors/claude-code-*/skills}/{proto.md,*/SKILL.md}"
>     rules:
>       required-structure:
>         schema: .claude/skills/proto.md
file: `.claude/skills/proto.md`
> name: '=~"^[a-z0-9-]+$"'
> description: 'string & != ""'
file: `.mdsmith.yml`
>       max-file-length:
>         max: 600

### 18. idea: When removing LLM tells, recast the sentence rather than swap the word, since a synonym yields different slop; and fix the draft, never loosen the linter config to make it pass
file: `.claude/skills/docs-author/SKILL.md`
> - **Catch the pattern, not the word.** Replacing
>   *delve* with *explore* yields different slop.
>   Recast the sentence so the word is not needed.
file: `.claude/skills/docs-author/SKILL.md`
> - **Linter configuration.** Do not edit
>   `.mdsmith.yml` to make a draft pass. Rewrite
>   the draft.

### 19. idea: A token budget is only accurate with the target model's tokenizer; heuristic counts are fast but skew on code-heavy files, and a single doc should get a set share (e.g. 20 to 30 percent) of the prompt budget
file: `docs/guides/metrics-tradeoffs.md`
> Tokenization happens before inference, so any LLM will read inputs as tokens. That means token budgets are only accurate when they use the same tokenizer as the target model. The trade-off is performance: exact tokenization is slower and needs vocab assets, while heuristic estimates are fast and model-agnostic.
file: `docs/guides/metrics-tradeoffs.md`
> 3. For token budgets, pick a target based on your context window and allocate a safe share per document (for example, reserve 20 to 30 percent of a prompt budget for a single doc). Choose an initial `tokens-per-word` value and adjust for code-heavy files.
