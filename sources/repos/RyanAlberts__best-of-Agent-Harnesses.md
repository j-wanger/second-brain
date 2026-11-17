---
repo: RyanAlberts__best-of-Agent-Harnesses
url: https://github.com/RyanAlberts/best-of-Agent-Harnesses
commit: 63e563fed765f82e93df916a12e24e8520b0b37c
studied: 2026-11-16
files_read: [README.md, comparisons/harness-engineering.md, comparisons/why-the-harness-matters.md, skills/evals/README.md, skills/claim-check/SKILL.md, skills/claim-check/scripts/stop_hook.py, skills/runaway-guard/references/how-it-decides.md, skills/runaway-guard/scripts/guard.py, skills/session-waste-report/SKILL.md, skills/session-waste-report/scripts/waste.py, skills/rules-to-guards/references/checkable-rules.md, skills/rules-to-guards/scripts/rules.py, skills/harness-test-drive/references/method.md, skills/harness-test-drive/scripts/mine_tasks.py]
---
A curated list and comparison pages about agent harnesses, plus a set of agent skills with Python scripts that audit coding-agent session transcripts and install guard hooks (claim checking, runaway/loop/spend limits, waste reporting, rule-to-hook conversion, harness test drives).

## Items

### 1. technique: Stop hook that blocks the agent from finishing once per reply if the last test run failed or files changed after the last passing run, and allows the stop on any error
file: `skills/claim-check/scripts/stop_hook.py`
>     if run["result"] == "fail":
>         detail = " (%s)" % T.safe_text(run["detail"], 80) if run["detail"] else ""
>         return "claim-check: the last test run failed%s. %s" % (detail, AGAIN)
>     if state["changed"]:
>         shown = T.safe_text(state["changed"][0], 120)
>         more = " and %d more" % (len(state["changed"]) - 1) if len(state["changed"]) > 1 else ""
>         return "claim-check: files changed after the last passing test run (%s%s). %s" % (shown, more, AGAIN)
file: `skills/claim-check/scripts/stop_hook.py`
>     except Exception:  # a guard bug must never trap a session: allow the stop
>         reason = None

### 2. technique: PreToolUse loop guard: block the 3rd identical call (tool name + input fingerprint) with no state-changing call between; read-only tools neither reset nor end a run; subagent spawns and polls never count
file: `skills/runaway-guard/scripts/guard.py`
> DEFAULTS = {"spend_cap_usd": 10.0, "warn_at": 0.8, "loop_repeats": 3, "failure_streak": 5}
file: `skills/runaway-guard/scripts/guard.py`
>     if tool in READ_ONLY_TOOLS:
>         agent["counts"] = ([c for c in counts if c[0] != fp] + [[fp, n]])[-MAX_COUNTS:]
>     else:  # anything else may have changed files or state: earlier repeats no longer count
>         agent["counts"] = [[fp, n]]
file: `skills/runaway-guard/references/how-it-decides.md`
> - Calls that start or message subagents: `Agent`, `Task`, `spawn_agent`, `send_message`, `followup_task`. Starting several subagents with the same prompt is a deliberate pattern.

### 3. technique: per-session dollar cap ($10 default) computed from transcript usage at list prices, unknown models priced as the most expensive of their family, blocking all calls except stop/final-answer tools so the agent cannot lift its own cap
file: `skills/runaway-guard/references/how-it-decides.md`
> **Models missing from the price table.** A newer model, such as the next Opus version, is priced like the most expensive known model of its family (Claude Opus, Sonnet, Haiku, or Fable, or GPT; any Codex model counts as GPT), and a model of no known family like the most expensive known model. The estimate is too high rather than $0, so the cap still holds.
file: `skills/runaway-guard/references/how-it-decides.md`
> The user runs these in their own terminal: at the cap, the agent's own tool calls are blocked, `status.py` included, so the agent cannot lift its own cap.
file: `skills/runaway-guard/scripts/guard.py`
> DEFAULTS = {"spend_cap_usd": 10.0, "warn_at": 0.8, "loop_repeats": 3, "failure_streak": 5}

### 4. finding: loop rule (3 identical calls, any non-read call resets) would have fired twice over 19,625 calls in 400 transcripts and 0 times replaying 14,663 calls; an edit-only-resets rule fired 71 times in 200 transcripts
file: `skills/runaway-guard/references/how-it-decides.md`
> **Calibration on real data.** Over 19,625 tool calls in 400 local Claude Code transcripts, the rule would have fired twice, both in one session that ran the same browser script three and four times in a row. Replaying the 15 busiest sessions through the hook (14,663 calls, subagents included), it fired zero times. A looser rule that only an edit resets would have fired 71 times in 200 of those transcripts (9,559 calls), mostly on browser screenshots taken between clicks.
file: `skills/runaway-guard/references/how-it-decides.md`
> **Calibration on real data.** Five failures in a row happened 5 times in 400 local transcripts. The replay of the 15 busiest sessions asked once in 14,663 calls.
limits: one author's local Claude Code transcripts; no labels for which firings were true loops; the doc states alternating A, B, A, B patterns are never caught.

### 5. technique: transcript waste report ranks token/dollar waste: same file read 3+ times unchanged, tool results over 10000 tokens carried in context, cache rewrites after gaps over the 300-second cache lifetime, and polling loops
file: `skills/session-waste-report/scripts/waste.py`
> OVERSIZED_TOKENS = 10000
> REREAD_MIN = 3          # reads of the same file, the same way, with no change between
> LOOP_MIN = 3            # the same call this many times in a row: a polling loop or an identical-call loop
> STREAK_MIN = 3          # failed tool calls in a row
> CACHE_LIFETIME = 300    # seconds: Anthropic's default prompt cache

### 6. idea: a context-file rule can become an enforcing hook only when a single tool call shows whether it was broken; order-dependent or judgment rules stay as advice
file: `skills/rules-to-guards/references/checkable-rules.md`
> A rule is **checkable** when one tool call, on its own, shows whether the rule was broken: the call runs a named command, touches a named file or folder, or uses a named tool. "Use pnpm, never npm" is checkable. "Keep functions short" is not, and neither is "run the tests before you commit", because that depends on the order of several calls. Checkable rules can become hooks; the rest stay as advice in the context file.
file: `skills/rules-to-guards/scripts/rules.py`
>     """(checkable rules, advice-only rules) from a rules.json file; RulesError when unusable."""

### 7. technique: mine harness eval tasks from a repo's own git history: commits touching source and tests (at most 30 files, 1000 lines), tests hidden, kept only if tests fail before and pass after, twice
file: `skills/harness-test-drive/scripts/mine_tasks.py`
> MAX_FILES = 30     # commits that change more files are too large for a task
> MAX_LINES = 1000   # same for added plus deleted lines
file: `skills/harness-test-drive/scripts/mine_tasks.py`
> A task is a past commit that changed both source files and test files. The
> task text is the commit message, the hidden tests are the commit's test-file
> changes, and the gold patch is the rest of the change. With --validate each
> task is checked in a fresh temporary copy of the repository: at the parent
> commit plus the hidden tests the test command must fail, and with the whole
> commit it must pass, twice (a changing result is flaky). Only tasks that pass
> that check are kept.

### 8. finding: holding model weights fixed and changing only the harness moves scores widely: ARC-AGI-3 30% to 95.5%, SWE-bench Pro 23% to 52%, and harness rankings barely transfer across models (rank correlation about -0.05)
file: `comparisons/why-the-harness-matters.md`
> - **ARC-AGI-3, same weights, 30% to 95.5%.** A bare frontier model was verified at about 30% on the private ARC-AGI-3 set. [Prime Agent](https://arxiv.org/abs/2608.23552), a self-improving harness from Prime Intellect, reached 95.5% with Opus 5, above the reported human-expert baseline.
file: `comparisons/why-the-harness-matters.md`
> - **SWE-bench Pro, harness-only swap, 23% to 52%.** [@joelniklaus](https://x.com/joelniklaus/status/2085725862142623875) held the model fixed and changed the harness: GLM-5.2 went from 23% to 52% pass@1, and Gemma 4 26B from 15% to 36%.
file: `comparisons/why-the-harness-matters.md`
> - **Rankings do not transfer.** [Harness-Bench](https://arxiv.org/abs/2605.27922) measured a rank correlation of about -0.05 between harness rankings on different models. The best harness for one model says almost nothing about the best harness for another.
limits: secondhand compilation of external sources (paper, practitioner post, talk); no trial counts or setups given in the repo; the repo notes "A score without the harness named is half a number" and that the result is a model-harness pairing.

### 9. idea: prefer thin harnesses that expose capabilities the model lacks (compaction, persistent REPL, sub-agents) over imposed procedure, and set explicit time and token budgets per goal so agents do not quit early
file: `comparisons/why-the-harness-matters.md`
> - Budget long-horizon runs explicitly: wall-clock time and tokens, per goal.
> - Prefer thin harnesses that expose capabilities over thick ones that impose procedure, and expect the right amount of harness to shrink as models improve.
file: `comparisons/why-the-harness-matters.md`
> 2. **More harness is not the claim. The right harness is.** YC's QM runs on three core tools and calls itself an "AGI-anticipating harness" (57:00). Prime Agent's rule (25:00) is to expose what the model cannot do for itself, such as compaction, a persistent REPL, and programmatic sub-agents, and to drop imposed procedure like fixed plan-act-critique loops, which models now run on their own.
