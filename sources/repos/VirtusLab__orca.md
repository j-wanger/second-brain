---
repo: VirtusLab__orca
url: https://github.com/VirtusLab/orca
commit: 026c41dafe82c9a24659e4f5b3c3afe578c0dfb0
studied: 2026-11-16
files_read: [README.md, AGENTS.md, adr/0011-reviewer-roster.md, adr/0013-persistent-plans.md, adr/0016-toolset-capability-axis-and-planner-network.md, adr/0018-stage-bound-flow-runtime.md, adr/0022-review-rework.md, adr/0024-format-gate-placement.md, docs/research/run-cost/01-development-plan.md, docs/research/run-cost/06-preamble-measurement.md, docs/research/run-cost/07-persistent-cli-session.md, docs/research/run-cost/08-re-review-payload.md, docs/research/run-cost/09-diff-vs-coordinates.md, docs/research/run-cost/11-repair-read-only.md, docs/research/run-cost/12-reviewer-tool-surface.md, flow/src/main/resources/orca/review/prompts/initial-review.md, flow/src/main/resources/orca/review/prompts/fix.md, flow/src/main/resources/orca/plan/prompts/critique.md, flow/src/main/resources/orca/prompts/progress-preamble.md, flow/src/main/resources/orca/prompts/interrupted-attempt.md, tools/src/main/resources/orca/agents/prompts/retry-tool.md, tools/src/main/resources/orca/backend/prompts/background-work-abandoned-at-turn-end.md, tools/src/main/resources/orca/backend/prompts/runtime-owns-git.md, tools/src/main/resources/orca/backend/prompts/readonly-turn.md, flow/src/main/scala/orca/review/ReviewLoop.scala, flow/src/main/scala/orca/review/ReviewerSelector.scala, flow/src/main/scala/orca/review/Lint.scala, flow/src/main/scala/orca/BoundedDiff.scala]
---
Orca is a Scala library and CLI for deterministic coding-agent workflows: flow scripts drive CLI agents (Claude Code, Codex, Gemini, OpenCode, Pi) through plan, implement, review-and-fix and PR stages, committing per stage so runs resume. Its ADRs and run-cost research notes hold measured results from its own runs.

## Items

### 1. idea: Put process requirements (review by another agent, formatting, committing, PRs) in deterministic code rather than coaxing agents to do them
file: `README.md`
> reviewed by another agent, don't try to coerce the agents; just express that
> requirement in code. Don't waste tokens on formatting, committing, or creating
> PRs - all of this can be handled by an ordinary script.
file: `tools/src/main/resources/orca/backend/prompts/runtime-owns-git.md`
> Git is managed by the runtime. Do NOT run `git commit`, `git push`, or create/switch branches — make your edits and leave them uncommitted in the working tree; the surrounding flow commits, branches, and pushes at the right points.

### 2. finding: Self-assessed severity labels were uninformative: across 205 findings in six runs, zero Critical, 80% Info, and the fixer declined none of 64 findings; severity and confidence gates were removed
file: `adr/0022-review-rework.md`
> > **Amendment (2026-08-27).** Severity does not stay: `Severity` and
> > `ReviewIssue.severity` are removed. Across 205 findings in six runs the label
> > produced zero Critical and 80% Info, and the fixer declined none of the 64
> > findings it received — so it never informed a decision. It follows confidence
> > out for the same reason: a self-assessed label tracks the model's mood, not
> > the defect.
limits: six runs of orca's own flows; no model or version named in the passage.

### 3. technique: Review loop without filtering: every finding reaches the fixer, the fixer must fix or decline with a reason, declines (not fixed claims) go to the next round, and the loop halts when a fix turn fixes nothing or a round cap hits
file: `flow/src/main/scala/orca/review/ReviewLoop.scala`
>   * The fixer reports which findings it fixed and which it declined, with a
>   * reason. The loop only re-evaluates when something was fixed — otherwise
>   * there is nothing new for the reviewers to find, so the loop halts.
file: `flow/src/main/scala/orca/review/ReviewLoop.scala`
>   * refused rather than missed — the one thing in the loop it could not have
>   * worked out by reading the code. The `fixed` titles do not: a reviewer told
>   * its finding was fixed is handed the answer it exists to work out for itself.

### 4. technique: Anti-deference reviewer prompt: a planned decision is evidence of intent, not correctness; mandatory-report categories; fix cost never a reason to withhold; follow the code whose assumptions the change relaxes
file: `flow/src/main/resources/orca/review/prompts/initial-review.md`
> The task above says what was decided, not that the decision is correct. A
> deliberate or planned choice is evidence of intent, not of correctness: "the
> plan says so" and "this looks deliberate" are never reasons to withhold a
> finding.
file: `flow/src/main/resources/orca/review/prompts/initial-review.md`
> Name the assumptions this change relaxes — a value that could not be absent and
> now can, a set that was bounded and now is not, an order or a uniqueness that
> was guaranteed and now is not, a caller that ran alone and now does not. Then
> read the code that still relies on each one.

### 5. technique: Reviewer roster with an LLM picker run once per loop, then per-round narrowing to reviewers that reported something last round, with a floor that re-runs the original pick rather than reviewing nothing
file: `flow/src/main/scala/orca/review/ReviewerSelector.scala`
>               val reported = previous.reviewersWithFindings
>               val narrowed = active.filter(e => reported.exists(_.id == e.id))
file: `adr/0011-reviewer-roster.md`
> - **Negative scope** in the closing line: state what the reviewer should
>   *not* review (e.g. "Do not review style, naming, performance, or test
>   quality unless the issue directly affects correctness."). This keeps
>   reviewers from drifting into each other's territory and producing
>   duplicate findings.

### 6. technique: Per-task review is one pass; a final whole-branch review-and-fix loop over everything since the run's start commit catches cross-task interactions, capped at 5 rounds, with leftovers listed in the PR
file: `adr/0022-review-rework.md`
> Verification moves to a **final whole-branch stage** after all tasks, running
> the multi-round review-and-fix loop over everything changed since the run
> started — base is the commit the run started at, recorded in the progress log at
file: `adr/0022-review-rework.md`
> > **Amendment (2026-09-12).** The cap is back to **5 rounds** for the built-in
> > flows' whole-run final review. Nothing reviews after this loop, and what it
> > leaves open is now listed in the PR body, so a round cut on cost is a finding
> > the PR reports open instead.

### 7. finding: Run cost baseline $44.64 for one run (21 sessions, ~340 turns, 36.5M prompt tokens); cache writes 46%, reads 40%, output 14%; caching already saved ~77%, so levers are prefix size and turn count
file: `docs/research/run-cost/01-development-plan.md`
> **Baseline: $44.64** — the run of 2026-08-01, `outcome: failed`, 21 sessions,
> ~340 turns, 36.5M prompt tokens (107k re-sent per turn; implementer 213k avg,
> 249k max). A prior *killed* run cost **$43.60** doing the same work. Split:
> cache writes 46%, cache reads 40%, output 14%, uncached input ~0%. Prompt
> caching was already on and had already saved ~77%; the levers are **prefix size
> and turn count**.
limits: one baseline run (outcome failed) plus one killed run; a fixed benchmark flow (T0.3) was specced but not built, and the doc says run-to-run noise exceeds most savings.

### 8. finding: The per-session preamble measured 32,119 prompt tokens (mean of five), of which ~2.0k is orca's and 83% the CLI's own system prompt and tool schemas; it is re-sent per API call, and reviewers made 9 to 20 API calls each
file: `docs/research/run-cost/06-preamble-measurement.md`
> **The figure holds.** A single-turn reviewer session measured **32,119 prompt
> tokens** (mean of five, spread 187 — 0.6%), against a claim of ~32.4k: within
> 1%. But only **~2.0k of it is orca's** — the standing rules (200), the reviewer
> identity prompt (940) and the review brief inside §4's 853-token residual. 83%
> is the backend CLI's own system prompt and tool schemas, which orca cannot
file: `docs/research/run-cost/06-preamble-measurement.md`
> measurements** (§9). The preamble size holds again — reviewer first calls came
> in at 32,109–33,022. Two other things did not. Reviewers here made **9 to 20 API
> calls each**, not one or two, so "an extra tool call" understates the cost by an
limits: five single-turn sessions for the size; one further run in the same repository for call counts; Claude Code backend.

### 9. finding: Background commands die at the turn boundary when each turn is a fresh CLI process: 7/7 interrupt events followed orphaned-background notifications, builds were killed and the agent reported unverified fixes; fixed by a system-prompt rule
file: `docs/research/run-cost/01-development-plan.md`
> **Problem.** Orca spawns a fresh `claude` process per turn and closes stdin
> (`ClaudeBackend.scala:210-215`), so work the agent left running dies at the turn
> boundary and `--resume` replays the leftovers next turn. In the baseline run
> **7/7** `[Request interrupted by user]` events landed 21–63 ms after an
> orphaned-background-task notification (13/13 across both runs); those turns made
> zero API calls; every backgrounded `sbt` build was killed, so the agent never
> read a build result, reported "fixed" unverified, and the review loop ran 11
> rounds. **~$8–12/run, and the run stops failing on unverified work.**
file: `tools/src/main/resources/orca/backend/prompts/background-work-abandoned-at-turn-end.md`
> When this turn ends, orca stops reading your output. Anything left running in the background is abandoned: you will never see its result, and it will either be killed or keep running unsupervised where it can corrupt the commit the flow is about to make. Never report a result you have not observed.
limits: two runs (baseline and a killed run); the ~$8–12/run is an estimate, not re-measured in the passage.

### 10. finding: Approval modes do not enforce read-only; only capability removal does: claude plan mode advertised the same tools and #73 measured 199 Bash calls with zero denials, while codex's sandbox and opencode's disabled tools blocked writes
file: `docs/research/run-cost/11-repair-read-only.md`
> Backends that **remove the capability** enforce it. Backends that **set an
> approval mode and ask the model to respect it** do not.
file: `docs/research/run-cost/11-repair-read-only.md`
> | claude | `--permission-mode plan` (`ClaudeArgs.scala:123`) | **not blocked** — the `init` tool list is byte-identical to default mode; #73 measured 199 `Bash` calls, zero denials, one wrote to `/tmp` |
limits: claude 2.1.222 for the reproduction; pi and gemini unverified (no measurement, no gemini credentials).

### 11. finding: Of 1016 reviewer Bash calls, 64% were search, reads and listings; 82% of git use re-derived the change set the prompt already carried, so two narrow MCP git tools replace Bash
file: `docs/research/run-cost/12-reviewer-tool-surface.md`
> **Most of what reviewers ran is already covered.** 64% of the 1016 measured
> `Bash` calls are search, file reads and directory listings — `Grep`, `Read`,
> `Glob` (§2). 3% write files or run programs and should simply stop.
file: `docs/research/run-cost/12-reviewer-tool-surface.md`
> **The git surface should be small.** 82% of git use re-derives the change set
> the prompt already carries. Only 12% reaches outside it, in 24 of 87 sessions.
> Two tools cover it: `git_show` and `git_file_at` (§6). No `git_diff`, no
limits: reviewer transcripts on disk plus 16 live probe runs (claude 2.1.222, `claude-opus-5`, $1.17 total).

### 12. finding: Handing reviewers coordinates instead of the inlined diff cost +32% turns, +27% tool calls and 3x the git calls per round, so the diff stays inlined with the base SHA added
file: `docs/research/run-cost/01-development-plan.md`
> characters, and it lets a shell-capable reviewer go deeper. Coordinates
> *instead of* the diff was measured and rejected: +32% turns, +27% tool calls,
> 3× the git calls per round.
limits: none stated in this passage; the underlying study (09) used transcripts of eight recorded runs and notes an adversarial critique overturned parts of its first analysis.

### 13. technique: Diffs inlined into prompts are bounded (128 KiB for review) by whole file sections, with a trailer naming every file left out, so a large change still produces a sendable prompt
file: `flow/src/main/scala/orca/BoundedDiff.scala`
>   val ReviewThreshold: Int = 128 * 1024
file: `flow/src/main/scala/orca/BoundedDiff.scala`
>     * inside a 200k context window. Measured over this repo's last 200 commits,
>     * a cap here leaves ~96% of change sets inlined whole (the median is 6 KB),
>     * while the largest, at 2.1 MB, fits no context window at all.
file: `flow/src/main/scala/orca/BoundedDiff.scala`
>     * Under the threshold the diff is returned untouched. Over it the result is
>     * as many whole file sections as fit, in the sample's file order, then a
>     * trailer naming every other file, with its line counts. Whole sections:
>     * cutting mid-file hands a reviewer part of a change, and a reviewer that
>     * judges a fragment as if it were the whole reports findings the rest of the
>     * file answers.

### 14. technique: Resume by re-seeding a lost agent session with an author-composed seed plus a progress preamble generated from the stage log, not by transcript replay; the agent is told to read files rather than trust memory
file: `adr/0018-stage-bound-flow-runtime.md`
> the seed. The seed is a single composed blob, not a transcript replay: cheap,
> predictable, free of re-applying past effects.
file: `flow/src/main/resources/orca/prompts/progress-preamble.md`
> Progress so far: completed {{completed}}.{{tree}} Their work is committed; a stage that did not complete left nothing behind. Read the files rather than assuming what earlier stages left. Continue from here.

### 15. technique: Structured-output retry re-prompts with the parser error and the failed response, and asks for the result through a StructuredOutput tool call
file: `tools/src/main/resources/orca/agents/prompts/retry-tool.md`
> Your previous response did not deliver a result matching the required schema.
> 
> Parser error:
> {{parseError}}

### 16. instance: Formatting runs inside the review loop at each round start so reviewers never spend turns on whitespace; telling the coder to format was rejected as unreliable and token-costly (unmeasured)
file: `adr/0024-format-gate-placement.md`
> - **Telling the coder to format.** Unreliable, costs coder tokens, and the
>   README's stance is that formatting is the script's job, not the agent's.
>   Rejected.
