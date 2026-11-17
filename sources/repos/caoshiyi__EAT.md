---
repo: caoshiyi__EAT
url: https://github.com/caoshiyi/EAT
commit: 0a90500b5f87c26d2fb11013b95591dcf81ed0f8
studied: 2026-11-16
files_read: [README.md, SKILL.md, agent_team/SUPERVISOR.md, agent_team/launch_stateless.sh, agent_team/launch_team.sh, agent_team/parse_team_config.py, ops/verify_iter.py, cleanroom/audit_clean_traces.py, cleanroom/audit_code_overlap.py, cleanroom/allowlist_proxy.py]
---
Evolving Agent Teams: a bash/Python harness in which a supervisor Claude Code session repeatedly designs a team of Claude Code agents (roles, prompts, phases), the team optimizes a program against a fixed eval, and the supervisor reflects on transcripts and score to redesign the next team within a dollar budget.

## Items

### 1. technique: The supervisor's only deliverable is a structured team config (roles, prompts, phases); it is denied Agent, Write and Edit tools so it cannot spawn agents or touch the solution.
file: `agent_team/launch_stateless.sh`
> CRITICAL: Your final output MUST end with the ---BEGIN TEAM_CONFIG--- / ---END TEAM_CONFIG--- block in the exact template format shown below. You may read files and run eval commands to inform your decisions, but you MUST NOT spawn agents or modify the task's files — your ONLY deliverable is the team configuration block. Do NOT skip the template.
file: `agent_team/launch_stateless.sh`
>             claude --print ${SUPERVISOR_MODEL:+--model "$SUPERVISOR_MODEL"} --dangerously-skip-permissions --output-format json --disallowedTools "Agent,Write,Edit,NotebookEdit${CLAUDE_EXTRA_DISALLOWED:+,$CLAUDE_EXTRA_DISALLOWED}" \

### 2. idea: A meta-agent should improve how the worker team is organized (roles, information flow, reflection), not supply domain hints, and should treat a reported plateau as a flaw in the team's approach rather than the problem's ceiling.
file: `agent_team/SUPERVISOR.md`
> The supervisor's job is to improve HOW the agent team works — the roles, collaboration structure, reflection mechanisms, and problem formulation. The supervisor must NOT give hints about specific optimizations of the task (e.g. CUDA techniques for a kernel).
file: `agent_team/SUPERVISOR.md`
> **Never blindly accept the team's claims of dead ends, ceilings, or "diminishing returns."** When agents report "we've hit the hardware limit" or "there's nothing left to optimize," that is almost always a statement about the team's current approach, not about the problem. The ceiling is the team's ceiling, not the problem's ceiling.

### 3. technique: After every team, the harness itself runs the official eval on the committed state and feeds that score, last 80 lines of each agent's result and score history back to the supervisor, independent of agents' self-reports.
file: `agent_team/launch_team.sh`
> # Official score of what the team left in place, independent of agents' self-reports
> EVAL_CMD="${EVAL_CMD:-bash eat/eval.sh}"
file: `agent_team/launch_team.sh`
> lines = text.split('\n')
> for line in lines[-80:]:
>     print(line)

### 4. technique: Dollar budget enforced in the loop: each session's total_cost_usd is booked (persistent sessions only by delta), remaining budget is stated in every supervisor prompt, and the loop stops when cumulative cost reaches the budget.
file: `agent_team/launch_stateless.sh`
> Total budget: \$$BUDGET. Spent so far: \$$CUMULATIVE_COST. Remaining: \$$(python3 -c "print(round($BUDGET - $CUMULATIVE_COST, 2))").
> Design the team size and agent timeouts accordingly — do not overspend.
file: `agent_team/launch_stateless.sh`
> # A resumed Claude session reports its total cost so far: book only the increase since that session was last booked

### 5. technique: A persistent supervisor session whose turn exceeds SUPERVISOR_REFRESH_COST dollars is replaced by a fresh session given a handover note: read the last three iterations' configs and evals, and open with a reflection on the team design.
file: `agent_team/launch_stateless.sh`
> # Persistent mode: after an iteration whose supervisor turn (with its retries) cost more than SUPERVISOR_REFRESH_COST
> # dollars, the next iteration starts a new supervisor session with a handover note; unset or 0 disables
file: `agent_team/launch_stateless.sh`
> 1. Read the record: at least the last three iterations' eat/log/iter_*/team_config.md and official_eval.txt,
>    eat/log/BUDGET.md, the task's results log, and the agents' notes they point to.

### 6. technique: When the supervisor's output has no "### Role:" lines, re-prompt up to 5 times with the template plus its previous output to reformat; each retry is costed and budget-checked.
file: `agent_team/launch_stateless.sh`
>     # Retry up to 5 times if no roles found (supervisor didn't follow template)
>     for RETRY in $(seq 1 5); do
>         if grep -q "^### Role:" "$TEAM_CONFIG"; then
>             break
>         fi

### 7. technique: An agent killed at its timeout is resumed once (15 minute cap, --max-turns 6) and told to stop working and write a final report; leftover background processes are killed by an environment tag.
file: `agent_team/launch_team.sh`
>         printf '%s\n' "Your time limit has been reached and your session was stopped. Do not start new experiments, evals or edits. Reply now with your final report: what you changed, the measured results with their run ids, what is still unfinished, and where your notes and candidate files are." \
>             | EAT_AGENT_TAG="$TAG" timeout --signal=TERM --kill-after=30 15m claude --print --resume "$SID" "${MODEL[@]}" --max-turns 6 \
file: `agent_team/launch_team.sh`
>     # Background jobs the agent started outlive it (each tool command runs in its own session); stop them by tag

### 8. technique: Independent verification re-runs the eval 3 times on the iteration's commit in a fresh git worktree and drops reads more than 2% below the best as co-tenant noise.
file: `ops/verify_iter.py`
> """Independent re-run of iteration N's committed state: three official evals (`bash eat/eval.sh` in a worktree of the
file: `ops/verify_iter.py`
> kept = [r for r in reads if r >= 0.98 * max(reads)] if reads else []  # a read > 2 % below the best one had a co-tenant

### 9. technique: Clean-room runs: bubblewrap sandbox with no network except a proxy allowing only Anthropic hosts, then an audit of every tool call in transcripts for web/network use, and a line-overlap check for code found only in forbidden post-cutoff sources.
file: `cleanroom/allowlist_proxy.py`
> The clean EAT run has no network of its own (bwrap --unshare-net); its only way out is this socket,
> bridged to 127.0.0.1 inside the sandbox by tcp2unix.py. Every denied request is logged.
file: `cleanroom/audit_code_overlap.py`
> Normalized source lines (whitespace collapsed, comments stripped, >= 30 chars) of the candidate are
> matched against (a) everything the sandbox allows (e.g. a pre-cutoff library snapshot, CUTLASS) and
> (b) forbidden sources (e.g. the post-cutoff versions of the same library). A line found in (b) but not
> in (a) could only have come from outside the clean room.

### 10. finding: In the MI350X kernel run, the supervisor used 42 distinct roles over 73 iterations; after iterations 57 and 58 shipped nothing it added an energy-auditor role for iteration 59, which set a new best (2.90×), and the run reached 3.03×.
file: `README.md`
> holding it back, and **creates the role that attacks it**. Over the 73 iterations of the MI350X run it used 42
> distinct roles, from a single `solo_optimizer` to an `energy_auditor` and a `lander`:
file: `README.md`
> The same pattern appears late in long runs. In the MI350X run, iterations 57 and 58 shipped nothing; the
> supervisor found that the team had been timing its ideas in a different regime from the eval, and wrote a new role
> for iteration 59:
file: `README.md`
> That iteration set a new best (2.90×), and the run went on to 3.03×. Every team config, prompt and transcript is in
limits: none stated (single run reported; no ablation against a fixed team in the repo).

### 11. finding: An EAT team's code policy (calling frozen Pi_05 and Claude) raised the RoboDojo leaderboard score from 11.4 to 62.1 on held-out seeds, above the best leaderboard entry (55.3).
file: `README.md`
> The starting policy is the Pi_05 VLA. The EAT team replaced it with Python code that calls the frozen Pi_05 and, at
> runtime, Claude, and raised RoboDojo's leaderboard score from 11.4 to **62.1 on held-out seeds, above every entry on
> the leaderboard (55.3, Oct 26, 2026)**.
limits: none stated (number of seeds and runs not given in this repo).
