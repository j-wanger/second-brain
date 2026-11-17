---
repo: alibaba__open-code-review
url: https://github.com/alibaba/open-code-review
commit: 04deca6721ec4fe2f74a6a0eb069d2a01b3d31cb
studied: 2026-11-16
files_read: [README.md, AGENTS.md, pages/src/content/docs/en/architecture.md, pages/src/content/docs/en/tools.md, pages/src/content/docs/en/faq.md, internal/agent/agent.go, internal/agent/grouping.go, internal/agent/util.go, internal/llmloop/loop.go, internal/llmloop/compression.go, internal/llmloop/tool_failure_streak.go, internal/config/template/template.go, internal/config/template/task_template.json, internal/config/toolsconfig/tools.json, internal/diff/resolver.go, skills/open-code-review-delegate/SKILL.md]
---
A Go CLI code-review agent (Alibaba's internal reviewer, open-sourced) that wraps a tool-using LLM loop in deterministic file selection, semantic file grouping into sub-agents, multi-round review, context compression and post-hoc comment anchoring.

## Items

### 1. idea: Split agent work so deterministic code owns the steps that must not go wrong (which files, which rules, where a comment lands) and the model owns only dynamic decisions and context retrieval.
file: `README.md`
> - **Incomplete coverage** — On larger changesets, agents tend to "cut corners," selectively reviewing only some files and missing others.
> - **Position drift** — Reported issues frequently don't match the actual code location, with line numbers or file references drifting off target.
file: `README.md`
> The root cause: a purely language-driven architecture lacks hard constraints on the review process.
file: `README.md`
> For review steps that *must not go wrong*, engineering logic — not the language model — guarantees correctness:
file: `skills/open-code-review-delegate/SKILL.md`
> A skill for performing AI code review where OCR provides deterministic engineering (file filtering, rule resolution) and the host agent performs the actual review using its own intelligence and tools.

### 2. finding: Against Claude Code with the same underlying model, the reviewer reports higher precision and F1 at about 1/9 of the tokens, with lower recall, on AACR-Bench (200 PRs, 1,505 annotated issues).
file: `README.md`
> > Compared to general-purpose agents (Claude Code), Open Code Review achieves significantly higher **Precision** and **F1** with the same underlying model, while consuming only **~1/9 of the tokens** and completing reviews faster. Note that its Recall is lower than general-purpose agents — a deliberate trade-off favoring precision over noise.
file: `README.md`
> A real-world code review benchmark built from **50** popular open-source repositories, **200** real Pull Requests, and **10** programming languages — cross-validated by 80+ senior engineers (**1,505** annotated ground-truth issues).
limits: the per-metric numbers are only in an image (imgs/benchmark-en.png), not in text; the model, number of runs and metric version (AACR-Bench later changed its default matching scheme) are not stated; benchmark and tool come from the same organisation.

### 3. technique: Before review, one LLM call over file metadata only (path, status, +/- counts, no diff content) groups related files; each group becomes a sub-agent with its own context, capped at 10 files, with token-budget splitting and fallback to one file per group.
file: `internal/agent/grouping.go`
> const maxFilesPerGroup = 10
file: `pages/src/content/docs/en/architecture.md`
> makes a single `GROUPING_TASK` LLM call carrying only file *metadata* —
> path, status (`ADDED` / `MODIFIED` / `DELETED` / `RENAMED`), and
> insertion/deletion counts — never diff content. The model returns a JSON
file: `pages/src/content/docs/en/architecture.md`
> Grouping is a best-effort optimisation, never a correctness gate: a
> failed, empty, or unparseable response logs a warning and falls back to
> one-file-per-group dispatch — exactly the old behaviour. The resulting

### 4. technique: A plan phase runs only when change size warrants it (one file of 50+ changed lines, or 2+ files totalling 100+), as a single tool-less call whose checklist is injected into the main prompt.
file: `internal/config/template/task_template.json`
>   "PLAN_MODE_LINE_THRESHOLD": 50,
>   "PLAN_MODE_GROUP_LINE_THRESHOLD": 100,
file: `internal/config/template/template.go`
> 	if maxFileChanged >= int64(t.PlanModeLineThreshold) {
> 		return true
> 	}
> 	if fileCount >= 2 && t.PlanModeGroupLineThreshold > 0 &&
> 		totalChanged >= int64(t.PlanModeGroupLineThreshold) {
> 		return true
> 	}

### 5. technique: Recall is raised by repeating the review loop per group (default 2 rounds); later rounds get earlier confirmed findings injected and drop the plan, which otherwise acts as a coverage ceiling, and stop on an aggregate token budget.
file: `internal/config/template/task_template.json`
>   "MAX_REVIEW_ROUNDS": 2,
file: `internal/agent/agent.go`
> 		// Round 2+ strips the plan to avoid it acting as a coverage ceiling.
> 		roundPlan := planResult
> 		if round > 1 {
> 			roundPlan = ""
> 		}
> 
> 		confirmedText := buildConfirmedCommentsBlock(confirmed)
file: `internal/agent/agent.go`
> 		if round > 1 && a.args.MaxTokensBudget > 0 && (a.budgetExceeded.Load() || a.runner.TotalTokensUsed() > a.args.MaxTokensBudget) {

### 6. technique: Three-zone context compression: the first 2 messages are frozen, the most recent complete rounds stay verbatim, older rounds are summarized into the user message; it starts async at 0.60 of MAX_TOKENS (200000) and runs synchronously at 0.80.
file: `internal/llmloop/compression.go`
> 	tokenSoftThreshold    = 0.60 // async background compression
> 	tokenWarningThreshold = 0.80 // immediate sync compression
file: `internal/llmloop/compression.go`
> // partitionMessages divides messages into frozen, compress, and active zones.
> // Frozen zone is always messages[0:2]. Active zone preserves the K most
> // recent complete rounds based on available token budget.
file: `internal/config/template/task_template.json`
>   "MAX_TOKENS": 200000,

### 7. technique: Repeated failures of the same tool in one task escalate: 1st is a plain error, 2nd names the repeat and suggests task_done, 3rd onward is reported as skipped so the model stops retrying; one run had retried a single finding 6 times.
file: `internal/llmloop/tool_failure_streak.go`
> // reworded, with no cap. One review run reattempted a single finding 6 times
> // before this existed. toolFailureResult tracks consecutive failures per
file: `internal/llmloop/tool_failure_streak.go`
> 			"%s has failed repeatedly for this task and has been skipped; it will not be retried further. "+
> 				"Move on to your next finding, or call task_done if you have nothing further to report.",

### 8. technique: The main loop nudges a turn with no tool calls ("You did not successfully call any tools...") and stops after 3 consecutive rounds without valid tool results, within a 100-request cap.
file: `internal/llmloop/loop.go`
> 			messages = append(messages, llm.NewTextMessage("user", "You did not successfully call any tools. Please try again or use task_done if finished."))
file: `internal/llmloop/loop.go`
> 	const maxConsecutiveEmptyRounds = 3
file: `internal/config/template/task_template.json`
>   "MAX_TOOL_REQUEST_TIMES": 100,

### 9. technique: The model never emits line numbers: it quotes the code it comments on (`existing_code`), and code resolves lines by whitespace-insensitive matching against diff hunks, then the full file, then an LLM re-location prompt, else line 0.
file: `internal/diff/resolver.go`
> // ResolveLineNumbers populates StartLine/EndLine on each comment by matching
> // the ExistingCode against the corresponding file's diff hunks (primary), or
> // falling back to scanning the full new-file content line-by-line.
file: `pages/src/content/docs/en/tools.md`
> Matching is **whitespace-insensitive**: lines are trimmed and diff
> `+`/`-` markers stripped before comparison, so indentation need not
> match exactly. As a last resort the comment is delivered with
> `start_line=0`, telling the user "the issue is real but you'll need to
