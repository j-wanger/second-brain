---
repo: jeduden__mdsmith
url: https://github.com/jeduden/mdsmith
commit: 28af6a912eaa37361e3a6419363d43400498b9d7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, .mdsmith.yml, .claude/settings.json, docs/guides/progressive-disclosure.md, internal/rules/MDS028-token-budget/README.md, plan/213_anti-slop-convention.md, plan/160_claude-code-skills-agents-hooks.md, internal/convention/convention.go, internal/integration/nollmtells_drift_test.go, editors/claude-code-autofix/hooks/hooks.json, .claude/skills/pick-plan/SKILL.md, .claude/skills/mdsmith-security-review/evals/README.md, .claude/skills/mdsmith-security-review/evals/cases.yaml, internal/secreview/skilleval_test.go]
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
