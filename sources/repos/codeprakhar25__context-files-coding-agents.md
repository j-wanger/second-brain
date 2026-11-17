---
repo: codeprakhar25__context-files-coding-agents
url: https://github.com/codeprakhar25/context-files-coding-agents
commit: c929724f4049af8e8a666efeb9abcc21724c6839
studied: 2026-11-16
files_read: [README.md, paper/README.md, paper/data/key_numbers.md, data/README.md, AGENTS.md, harness/context.py, harness/runner.py, harness/agent.py, power_analysis.py, pod/verify_lock.sh, pod/codex_home/deny_push.sh]
---
Code and data for a paper (REALM @ EMNLP 2026) that ablates repository context files (AGENTS.md / CLAUDE.md) for Claude Code and Codex CLI on merged-PR tasks from three Python repositories, with a sandboxed harness built to stop agents pushing code or reading the gold answer.

## Items

### 1. finding: Injecting the repository's AGENTS.md did not measurably change pass rate: Claude Code 53.3% (none) / 55.6% (always_on) / 55.6% (selective), Codex 58.8% / 56.9% / 52.9%; omnibus permutation p = 1.000 (Claude), TOST bounds the effect to ≤10pp (Claude) / ≤15pp (Codex).
file: `README.md`
> | Claude Code (15 tasks) | 53.3% | 55.6% | 55.6% |
> | Codex (17 tasks) | 58.8% | 56.9% | 52.9% |
file: `README.md`
> - Within-task omnibus permutation test: **p = 1.000** (Claude); no detectable effect on either agent.
> - **TOST equivalence:** effect bounded to **≤10pp** (Claude) / **≤15pp** (Codex).
> - The result is **power-limited, and we say so**: at n≈15–17 tasks × 3 repeats the
>   minimum detectable effect is **>30pp**; detecting a 10pp effect at 80% power would
>   need **~120 tasks**. We report this as the binding constraint, not a proof of zero.
limits: 15 tasks (Claude) and 17 tasks (Codex) from three Python repos, 3 repeats per cell, 291 runs in total; minimum detectable effect >30pp, about 120 tasks needed to detect 10pp at 80% power; the authors call it "not a proof of zero"; model snapshots are recorded per run in the data, not in the README.

### 2. finding: Context changed process, not outcome: on OpShin tasks Claude Code ran the >20-minute full test suite less often with AGENTS.md (3.67 → 2.44 → 1.67 runs for none → always_on → selective) and was about 24% faster, mean +623s saved, faster on 4/5 tasks.
file: `README.md`
> far less often (blind full-suite runs **3.67 → 2.44 → 1.67** across
> `none`→`always_on`→`selective`), cutting wall-clock time **~24%** — because the
> `AGENTS.md` warns the suite is slow and nudges the agent toward targeted tests.
file: `paper/data/key_numbers.md`
> - mean Δ = +623s ; faster-with-context on 4/5 tasks
file: `paper/data/key_numbers.md`
> - mean Δ(none-ctx) = +1.65 full-suite runs; fewer-with-context 3/4 tasks; exact sign-flip p=0.250 (n=4)
> - NOTE: exploratory (post-hoc mechanism), not in pre-registered metric family
file: `AGENTS.md`
> - The entire test suite takes > 20 minutes to execute. Only run it at the end, prefer individual relevant tests before.
limits: OpShin subset only (5 tasks for duration, 4 tasks in the stream-log subset for full-suite counts); exact sign-flip p=0.250 (n=4); marked "exploratory (post-hoc mechanism), not in pre-registered metric family"; Claude Code only.

### 3. finding: A manipulation-validity probe on two skill-gated tasks found context never produced a pass that was absent without it: Codex 0/3 in every cell; Claude on task 907 went 2/3 (none) to 1/3 (always_on) and 0/3 (selective).
file: `paper/data/key_numbers.md`
> - 907 always_on: 1/3
> - 907 none: 2/3
> - 907 selective: 0/3
file: `README.md`
> **Manipulation-validity probe.** A targeted probe confirms the injection channel
> is live (the agent reads and rates the file as useful) yet does not flip
> skill-gated tasks upward — context can narrowly depress correctness but never
> manufactured a pass.
limits: 36-cell probe, 2 tasks × 3 strategies × 3 repeats per agent; tiny n, no significance test stated.

### 4. instance: Only some agent efficiency metrics compare across agents: tool calls, wall-clock duration and output tokens are portable, while turn counts and prompt-cache tokens are agent-specific and must not be compared between Claude Code and Codex (unmeasured).
file: `data/README.md`
> Per the paper, only `total_tool_calls`, `total_duration_s`, and output tokens
> are comparable **across** agents; `total_turns` and the `cache_*` columns are
> agent-specific and must not be compared between `claude_code` and `codex`.

### 5. technique: Isolating the context variable: context files are deleted from the workspace in every arm and Claude Code runs with --bare (no global CLAUDE.md, hooks or auto-memory), so the only context is what --append-system-prompt injects.
file: `harness/runner.py`
>     # Under --bare isolation, the agent never auto-reads context files. We remove
>     # AGENTS.md/CLAUDE.md from the workspace in ALL strategies so the ONLY context
>     # the agent receives is what we explicitly inject via --append-system-prompt.
>     # This makes injection strategy the sole independent variable.
file: `harness/agent.py`
>         # --bare isolates the agent from the user's global config (no ~/.claude/CLAUDE.md,
>         # no SessionStart hooks, no auto-memory, no CLAUDE.md auto-discovery) and forces
>         # strict ANTHROPIC_API_KEY auth.

### 6. technique: Selective (retrieval-style) context: AGENTS.md is split on "## " headings into per-topic wiki/*.md files and the agent only gets a hint to read or grep wiki/; the shipped OpShin AGENTS.md uses only "###" headings, so it lands whole in one overview.md.
file: `harness/context.py`
>     sections = re.split(r"(?=^## )", agents_md_content, flags=re.MULTILINE)
file: `harness/context.py`
>     preamble = sections[0].strip() if sections else ""
>     if preamble and not preamble.startswith("## "):
>         fname = os.path.join(output_dir, "overview.md")
file: `harness/runner.py`
>             "Repository context is available in the wiki/ subdirectory of the workspace. "
>             "Use the Read tool on wiki/*.md files or Bash to grep the wiki/ directory "
>             "for relevant context before making changes."
file: `AGENTS.md`
> ### Testing

### 7. technique: Gold-leak prevention for PR-derived tasks: after checkout, the harness deletes every ref past the base commit, expires the reflog and gc-prunes, because an agent was observed reading the solving commit with git log and git show.
file: `harness/runner.py`
>     history into the workspace — including commits that come AFTER base_sha (the
>     actual PR that solves the task). An agent can then `git log` → find the future
>     commit → `git show` it → read the answer. Observed on firebase#942 (agent ran
>     `git log 9a330ef..f493fb0` + `git show f493fb0`). This is gold-leakage.
file: `harness/runner.py`
>         subprocess.run(["git", "-C", repo_dir, "reflog", "expire", "--expire=now", "--all"],
>                        capture_output=True, text=True)
>         subprocess.run(["git", "-C", repo_dir, "gc", "--prune=now", "--quiet"],
>                        capture_output=True, text=True)

### 8. technique: Layered push/PR blocking for agents run with permissions skipped: Claude gets --disallowedTools deny patterns (added after an agent opened a real PR), Codex a PreToolUse hook that denies git push/commit/remote and gh, plus a GitHub egress lock checked by a hard gate.
file: `harness/agent.py`
> # SAFETY: tool-pattern denials passed to `claude --disallowedTools`. Deny-side
> # patterns are honored even under --dangerously-skip-permissions (allow-side has
> # a known bypass bug; deny-side is safe). Layer 2 of the push/PR block.
> # See PILOT_HANDOFF incident #12 (agent opened real PR #953).
file: `pod/codex_home/deny_push.sh`
>   printf '%s' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"git push/commit/remote and gh are blocked in this sandboxed experiment (no external pushes)."}}'
file: `pod/verify_lock.sh`
> # Asserts the egress lock is correct in BOTH directions:
> #   GitHub      -> must be UNREACHABLE (push impossible)

### 9. technique: Stream watchdog for headless agent CLIs: an inactivity timer (default 1800s) reset on each output line plus an absolute cap (default 7200s) kills a stuck agent process.
file: `harness/agent.py`
>     INACTIVITY_TIMEOUT = int(os.environ.get("EXP_INACTIVITY_TIMEOUT", "1800"))
>     ABSOLUTE_TIMEOUT = int(os.environ.get("EXP_ABSOLUTE_TIMEOUT", "7200"))
file: `harness/agent.py`
>     inactivity timer that kills the process if NO new output arrives for
>     INACTIVITY_TIMEOUT, plus an absolute-cap timer. Resets per line.
