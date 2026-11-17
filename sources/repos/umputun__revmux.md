---
repo: umputun__revmux
url: https://github.com/umputun/revmux
commit: 8f8db6dc1b5cacfa5e99c4770cda4f0bb6b942b3
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, CHANGELOG.md, .claude/rules/executor.md, .claude/rules/pipeline.md, .claude/rules/prompts.md, app/prompt/defaults/prompts/synthesis.md, app/prompt/defaults/prompts/verify.md, app/prompt/defaults/prompts/profiles/comprehensive.md, app/prompt/compose.go, app/pipeline/find.go, app/pipeline/synthesize.go, app/pipeline/verify.go, app/pipeline/stagger.go, app/executor/claude.go, app/executor/codex.go, app/executor/proc.go, app/executor/executor.go, .claude-plugin/skills/revmux/SKILL.md, .claude-plugin/skills/revmux/scripts/analyze-corpus.py, docs/backlog/skill-md-past-the-compaction-reattach-ceiling.md, docs/plans/completed/20260728-init-and-self-reflection.md]
---
revmux is a supervisor that runs a multi-agent review (claude and codex CLIs as subprocesses) through three fixed stages, find, synthesize, verify, and returns verified findings as JSON to a calling coding agent.

## Items

### 1. idea: Run sub-agents as supervised OS subprocesses rather than in-session fan-out, so the caller owns watchdogs, kill, retry, progress and a run archive; this buys control, not speed.
file: `CLAUDE.md`
> It exists because agent fan-out driven from inside an AI coding session is unobservable and unrecoverable:
> agents go silent for minutes, sometimes never return, and the caller has no timeout, no kill, no retry and no progress.
file: `CLAUDE.md`
> A subprocess does not make the model faster.
> What it buys is control — a watchdog that notices a stall, a kill and retry the caller owns,
> a live view of every agent, per-agent token counts, and a run archive to debug a bad review afterwards.

### 2. technique: Separate find, synthesize and verify stages: the synthesizer only merges text (no file access, drops nothing, confidence = min(99, highest + 10 per extra distinct source)); verifiers alone read code and return one verdict per finding.
file: `app/prompt/defaults/prompts/synthesis.md`
> **Work from the findings text below and nothing else. Do not open files, do not run `git diff`, `rg`
> or any other command, and do not go looking at the code.**
file: `app/prompt/defaults/prompts/synthesis.md`
> 3. Confidence on a merged finding is `min(99, highest confidence + 10 * (distinct sources - 1))`.
>    A source is a process. One process reporting the same problem under two of its lenses is still one
>    source and earns no boost.
file: `app/prompt/defaults/prompts/synthesis.md`
>    and routed to the verifier like any other. Low confidence calls for verification, not suppression:

### 3. technique: Corroboration counts processes, not prompts, and attribution is computed in code from merged input ids rather than exposed as a field the model could fill.
file: `app/pipeline/synthesize.go`
> // synthesized is the wire shape of one merged finding: a Finding plus the ids of the inputs it came
> // from. Go derives sources and lenses from those ids, so no schema exposes sources — a field the model
> // can fill is a field it will fill.

### 4. technique: Avoid anchoring: the second-model reviewer runs as a parallel peer, never seeing others' findings, and prior review rounds are injected only with a fixed guard telling agents to re-judge independently.
file: `app/prompt/compose.go`
> // historyGuard closes the injected prior-round block. It lives here rather than with whatever builds
> // the inventory because the data and the guard must not be separable: an agent told a prior round
> // flagged something tends to confirm it rather than judge it, which is the anchoring failure that
> // makes codex a peer rather than a second pass.
file: `app/prompt/compose.go`
> Re-evaluate everything independently. A prior round reporting an issue is not evidence that it is real,
> and a prior round missing one is not evidence that it is absent.

### 5. technique: Never hand all findings to one verifier: verifiers run in parallel per directory group (directories under 2 findings merged), because a verifier holding the full list anchors on the first few and rubber-stamps the rest.
file: `.claude/rules/pipeline.md`
> **Never hand the whole findings list to one verifier.**
> Materiality is a per-claim judgment, and a verifier holding the full list anchors on the first few,
> then rubber-stamps or batch-rejects the rest.
file: `app/pipeline/verify.go`
> // thinGroup is the size below which a directory does not earn its own verifier and is merged with
> // the other thin ones. One finding is not worth a process of its own. Source mode never consults it:
> // what justifies the merge is directory locality, which a per-agent bucket does not have.
> const thinGroup = 2

### 6. instance: Verifier prompt applies a materiality test (can it happen, does it matter, is the fix worth its blast radius) and judges the finding, not the reviewer's confidence. (unmeasured)
file: `app/prompt/defaults/prompts/verify.md`
> Judge the finding, not the reviewer. A confident description is not evidence, and a hedged one is not
> a reason to reject. Where the code contradicts the finding, say so and reject it.
file: `app/prompt/defaults/prompts/verify.md`
> 3. **Is the fix worth it?** Severity measures the value of fixing; the fix's blast radius measures what
>    fixing costs and risks.

### 7. technique: Degrade, never abort: each finder gets one launch plus one retry after a jittered pause, then is marked degraded; synthesis is told the real source roster; a run where every source degraded is an error, not an empty report.
file: `app/pipeline/find.go`
> // maxAttempts is one launch plus one retry. A second failure degrades the source and the run
> // continues, because one flaky agent must not waste every other agent's work.
> const maxAttempts = 2
> 
> // errNoSources is what a run with nothing reporting returns. A clean empty report would tell a
> // scripted caller the code is fine.
file: `app/pipeline/synthesize.go`
> // sourcesBlock states what actually ran. A degraded source has to be loud here as well as in the JSON
> // and the markdown banner, since the prompt tells the model to take this roster as fact rather than infer
> // the source count from the findings.

### 8. finding: Trimming a headless reviewer's context with a tool allowlist, no MCP servers and project-only settings cut prompt tokens from 54,814 to 38,322.
file: `.claude/rules/executor.md`
>   One headline number, reproducible: 54,814 prompt tokens to 38,322 on the revmux tree, this machine's
>   config, claude 2.1.260, 2026-09-04.
file: `app/executor/claude.go`
> // args builds the invocation. The three context-trimming flags — the --tools allowlist,
> // --strict-mcp-config with no --mcp-config, and --setting-sources project — cut what a reviewer
> // carries before it reads anything, and they reach only this child.
limits: one measurement on one machine's config, claude 2.1.260, 2026-09-04; source says savings per flag depend on the config ("on a config with no MCP servers the middle one saves nothing at all"); CLAUDE.md files still load.

### 9. finding: An idle-output watchdog killed a working synthesis agent twice at 120.2s while it composed one large structured tool call over 39 findings; streaming partial tool-input deltas fixed liveness at a cost of 80-84% larger logs.
file: `.claude/rules/executor.md`
>   measured killing synthesis twice at exactly 120.2s as it merged 39 findings, then failing the run.
file: `.claude/rules/executor.md`
>   deltas out of the log. The cost is archive size, and it is not small: measured at 80-84% growth per
>   agent tee, where the deltas are 44-46% of the file.
limits: none stated (observed on the author's runs; count of runs not given beyond "twice")

### 10. finding: A permission mode that silently denies unlisted tools made review agents fall back to reading files instead of running `git diff`, so a diff-scoped review silently became a whole-tree review.
file: `.claude/rules/executor.md`
>   prompted, and revmux passes no `--allowedTools`, so every Bash call an agent makes is refused —
>   including the `git diff` the whole design depends on, since `CLAUDE.md` has agents run diff commands
>   themselves. The agent does not fail: it says "Bash is denied in this mode" and reads files instead,
>   so a diff-scoped review silently becomes a whole-tree review with the delta guessed.
limits: none stated (observed outcome, no count)

### 11. instance: A Bash denylist cannot make an agent read-only, since shell redirects are syntax, not commands; read-only rests on the prompt plus removing edit tools, and anything stronger needs a read-only checkout. (unmeasured)
file: `.claude/rules/executor.md`
>   `auto` was measured allowing `echo ... > main.go` and `rm -f main.go` to delete a tracked file, so
>   the exposure is real — but a shell can write through a redirect, which is syntax rather than a
>   command and cannot be denied by name at all, so a Bash denylist buys a fraction of a guarantee while
>   costing real capability.

### 12. technique: Classify CLI failures from only the output tail on non-zero exit, because a reviewer's own findings text often contains phrases like "rate limit" or "API Error".
file: `app/executor/codex.go`
> // classify tiers a failed run: transient hiccup, quota, or a hard diagnostic. Patterns are consulted
> // only on a non-zero exit and only against the tail plus the one stderr diagnostic line, and an idle
> // timeout never becomes an error, since the caller retries that on its own.
file: `.claude/rules/executor.md`
>   A review agent's findings text will literally contain the words "rate limit" and "API Error"
>   when it is reviewing code that handles rate limits — including this project's own code.

### 13. technique: Prompt variables carry file paths, never file contents, so scope and context files cannot bloat a prompt; agents read what they need.
file: `app/prompt/compose.go`
> // Vars holds the {{VAR}} substitutions for one composed prompt. Context variables carry absolute
> // paths, never file contents, and an absent one carries the caller's "none provided" placeholder —
> // Compose never invents one.

### 14. technique: Staggered launch: the first agent starts alone and the rest are released on its first model output (prose or tool call) or after a delay, with a separate parallelism cap.
file: `app/pipeline/stagger.go`
> // stagger releases agents onto the runners and caps how many run at once. The agent at index 0 goes
> // immediately; every other waits until that leader produces real activity or stagger-delay elapses.

### 15. finding: Delegated round preparation took 65 to 156 seconds over eight archived rounds, and wall-clock tracked output tokens at a flat rate, so latency came from generated prose and turns, not tool latency.
file: `.claude-plugin/skills/revmux/SKILL.md`
> Measured over eight archived rounds it ran 65 to 156 seconds, and the wall-clock tracked output tokens
> at a flat rate across all eight — so what makes it slow is prose written and turns taken, not tool
> latency.
limits: eight archived rounds; no model or setup stated.

### 16. idea: Long skill files lose their later steps after context compaction (only the first ~5k tokens re-attach); keep the skill as dispatch plus non-negotiables and move step detail into references read at the moment of use.
file: `docs/backlog/skill-md-past-the-compaction-reattach-ceiling.md`
> Auto-compaction re-attaches only the **first 5,000 tokens** of each invoked skill, under a 25,000-token
file: `docs/backlog/skill-md-past-the-compaction-reattach-ceiling.md`
> So in any session that compacts, the agent finishes the review against a copy of its own instructions
> that stops partway through Step 4. Nothing fails loudly; it improvises, and the improvisation looks like
> a plausible review turn.
file: `docs/backlog/skill-md-past-the-compaction-reattach-ceiling.md`
> The fix is the same shape: move the steps that matter at a specific moment into references the agent
> reads then, and leave SKILL.md as dispatch plus the non-negotiables.

### 17. technique: The run archive (composed prompts, raw outputs, per-stage findings) is analysed by an encoded script so an agent can propose edits to its own lens prompts, with corrected metric readings baked in after hand analyses were retracted.
file: `.claude-plugin/skills/revmux/scripts/analyze-corpus.py`
> Self mode's job is to hand the user conclusions, not numbers. Every measurement below was worked out by
> hand once, and doing that again per session is slow and gets it wrong: three of the conclusions reached
> that way were retracted, each because a number meant something other than it looked like. They are
> encoded here so the analysis starts from the corrected reading.
