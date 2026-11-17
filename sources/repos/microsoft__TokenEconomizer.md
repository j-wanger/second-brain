---
repo: microsoft__TokenEconomizer
url: https://github.com/microsoft/TokenEconomizer
commit: d58755d849cd9157d29aef539f2beab3d5fee0fc
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, docs/PLUGIN.md, experiments/README.md, tokeneconomizer/microskills/lifecycle.py, tokeneconomizer/loopguard/rules.py, tokeneconomizer/loopguard/envelope.py, tokeneconomizer/plugin/denylist.py, tokeneconomizer/plugin/config.py, tokeneconomizer/plugin/hook.py]
---
TokenEconomizer is a hook-based plugin for black-box coding agents (Claude Code, Codex, Copilot CLI, Pi) that learns from a repository's finished sessions to cut cost in later ones, via injected repository facts (micro-skills), pruning of unused tools, and an LLM-judged failure-loop guard. The repo also holds the benchmark harness behind its paper.

## Items

### 1. idea: Cut an agent's cost without touching the agent by learning across sessions in the same repository: repeated cost comes from rediscovered facts, unused tool schemas sent every turn, and repeated failing loops.
file: `README.md`
> Coding agents are built to finish tasks, not to keep them cheap. Every turn pays again for the
> agent's instructions, every loaded tool, and the conversation so far. Developers use the same
> agent on the same repository again and again, so much of that cost repeats: the same facts
> rediscovered, the same unused tools sent, the same kinds of failing loops.
file: `README.md`
> - **Work through what the agent already reads.** Facts enter the context at session start, and
>   tools are removed through the agent's own settings, so nothing depends on the agent learning a
>   new tool.

### 2. finding: On 277 SWE-Bench tasks from six repositories, mean cost fell 18.4–30.9% across five agent–model combinations, cheaper in all 30 repository x combination cells, Pass@1 up in 4 of 5; per cell 5–40%, Web-Bench 16–21% lower.
file: `README.md`
>   Our measurement on SWE-Bench tasks: <b>18.4–30.9% lower mean cost</b> across five agent–model
>   combinations, cheaper in <b>all 30</b> repository × combination cells, and Pass@1 up in
>   <b>4 of 5</b>. <a href="#results">Results</a>
file: `README.md`
> The paper ran five agent–model combinations on the same 277 SWE-Bench tasks from six repositories.
> Each task ran as its own session, and each repository's tasks ran in order, starting with nothing
> learned. Costs include every model call TokenEconomizer made. Within each repository and
> combination, cost fell by 5–40%. The savings held on Web-Bench (16–21% lower) and on two
file: `experiments/README.md`
> Every arm, the baseline included, runs behind an answer-key guard that blocks the benchmarks'
> public answers on GitHub. The rtk binary is downloaded into `$DATA/scaffolds`.
limits: seeds 0, 1 and 2 per lane; Pass@1 fell in one combination (−1.0 for Claude Code with Opus 4.8, per the README teaser text); the plugin differs from the experimental setting (unit of work, injection channel, redirect instead of kill), so "its effect is not inherited from the experiments" for the redirect; security benchmarks not run or graded by this harness.

### 3. technique: Learned-fact lifecycle: a fact is injected only after 3 confirmations on tasks that edited different files, contradictions weigh 5x a confirmation with recency decay 0.8, high-stakes facts retire on one contradiction, and injection requires a 40% firing rate over at least 4 tasks.
file: `tokeneconomizer/microskills/lifecycle.py`
> K_PROMOTE   = 3      # confirmations (drifted, where drift applies) to promote -> ACTIVE
> GAMMA       = 0.8    # recency decay per task-ago
> LAMBDA      = 5.0    # contradiction weight (asymmetry: fail toward retirement)
> SCORE_FLOOR = 0.0    # retire ACTIVE when recency score < floor
> HARD_KILL   = True   # high-stakes fact: single clean contradiction retires now
> FIRE_GATE   = 0.40   # inject only if firing rate on this repo >= 40%
> FIRE_MIN_N  = 4      # ...measured over at least this many exercised tasks
file: `tokeneconomizer/microskills/lifecycle.py`
> A fact is a CANDIDATE until it is confirmed on K_PROMOTE tasks -- tasks that edited different
> files, for a fact about the code (stable across the repository's history, not one task's

### 4. technique: Evidence-based tool pruning: a tool unused over 10 prompts across at least 2 sessions, or over 5 sessions, is denied via the agent's own settings, written only after 60 idle minutes so a resumed conversation does not rewrite its prompt cache.
file: `tokeneconomizer/plugin/config.py`
>     toolprune_evidence: int = 10
>     toolprune_min_sessions: int = 2
>     toolprune_sessions: int = 5
>     toolprune_quiet_minutes: int = 60
file: `tokeneconomizer/plugin/denylist.py`
>     Codex 0.163.0 and Copilot 1.0.102 (docs/PLUGIN.md §3): a running session keeps the tools
>     it started with; a conversation resumed after the change sends the new tools, which
>     re-writes its whole history to the prompt cache -- hence the wait.

### 5. finding: Replaying 61 recorded Claude Code sessions (12 projects, 893 prompts), pruning after 10 unused prompts in any single session made 7 wrong prunes; requiring 2+ sessions (or 5 sessions) made 1 wrong prune while still leaving out 512 tools.
file: `docs/PLUGIN.md`
>   (12 projects, 61 sessions, 893 prompts) through the plugin's hooks and fold, against one tool
>   catalog, and counting a tool a later session used as a wrong prune:
file: `docs/PLUGIN.md`
>   | 5 sessions (the earlier rule) | 7 | 1 | 340 |
>   | 10 prompts over 2+ sessions, or 5 sessions (the current default) | 8 | 1 | 512 |
>   | 10 prompts (`toolprune_min_sessions=1`) | 8 | 7 | 628 |
file: `docs/PLUGIN.md`
>   Ten prompts in one session pruned tools the next session needed (`ListAgents`,
>   `SendMessage`, a connector's tools): a session's prompts are one piece of work.
limits: one machine's recorded sessions; one tool catalog; Claude Code only.

### 6. technique: Two-tier loop guard: a free rule gate decides if a turn is worth a paid LLM judge; the judge aborts only at confidence >= 0.7, spares productive or ambiguous turns, and a hard backstop at 2.5x the p90 resolved-turn envelope fires regardless of the judge.
file: `tokeneconomizer/loopguard/rules.py`
>     "judge_confidence": 0.7,  # LLM trace-judge must be >=this confident to drive an abort
>     "backstop_mult": 2.5,     # HARD backstop: beyond this multiple of the envelope, a
>                               # stuck trajectory aborts REGARDLESS of the judge's verdict.
>                               # A judge can read multi-file thrashing far past the envelope
>                               # as "exploration"; it must not be able to veto such an
>                               # outlier.
file: `tokeneconomizer/loopguard/rules.py`
>     TIER 0 — cheap rule-based GATE (free, every turn): gate_for_judge(). Decides only
>         whether the recent trace is WORTH a paid look. Permissive; productive trajectories
>         mostly keep it closed, so the judge is rarely consulted (this is what makes the
>         judge not a per-step tax).
file: `tokeneconomizer/loopguard/rules.py`
>     "envelope_pct": 90,       # use the p90 of resolved turns (NOT max): one very long

### 7. finding: Replayed through the guard, recorded SWE-bench turns ended well in 85.6% (Claude Code, 13,312 sessions), 84.5% (Copilot, 6,710) and 87.8% (Codex, 2,653), and the judge's gate opened in only 18.1%, 15.8% and 5.8% of them.
file: `docs/PLUGIN.md`
> reported. Replayed through the guard, the recorded SWE-bench sessions end well in 85.6% of
> turns on Claude Code (13,312 sessions), 84.5% on Copilot (6,710) and 87.8% on Codex (2,653), and
> the judge's gate opens in 18.1%, 15.8% and 5.8% of them.
file: `docs/PLUGIN.md`
>   not on a real spiral, and whether a nudge changes a looping model's course is not established
limits: replay of recorded benchmark sessions, not live use; whether a redirect changes a looping model's course is "not established"; a turn with no recognised verification counts as ended green.

### 8. instance: In interactive use the loop guard redirects the agent with a mid-turn note and then only tells the person how to stop; it never kills the turn, unlike the autonomous benchmark arm that aborted and resumed (unmeasured).
file: `docs/PLUGIN.md`
> | Still stuck after the redirect | terminal abort, in autonomous runs | a one-line **notice** to the person, ending with how to stop the turn on that agent and in that mode (§3); the plugin never stops a turn, and `loopguard: stop` is read as `nudge` | Not every agent's hooks can stop a turn (Codex and Copilot ignore `continue: false`), and the person decides: the benchmark guard's own design note says "interactive callers should map it to a hand-off" |

### 9. idea: Measure agent cost as billed: most session tokens are cached re-reads, so compute cost with cache pricing and charge the optimizer's own model calls to the same ledger.
file: `README.md`
> - **Count cost as it is billed.** Most tokens in a session are cached re-reads, so cost is
>   computed with cache pricing, and it includes the plugin's own model calls.
file: `experiments/README.md`
> against the baseline. Cost is in cache-aware effective tokens and includes the arm's own model
> calls.

### 10. technique: Hooks that add context or guards to an agent fail open: any exception yields an empty, no-change output and a logged traceback, and no hook waits on a model call (judge runs as a detached job).
file: `docs/PLUGIN.md`
> Every hook fails open: any error becomes an empty output (no change) and a traceback in
> `~/.tokeneconomizer/errors.log`. The hooks are stdlib only, and none waits on a model call.
file: `tokeneconomizer/plugin/hook.py`
>         return {}
