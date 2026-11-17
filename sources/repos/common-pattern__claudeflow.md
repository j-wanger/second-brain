---
repo: common-pattern__claudeflow
url: https://github.com/common-pattern/claudeflow.git
commit: 38bea792d2b271c24f57b24cb19dc3597795a861
studied: 2026-11-16
files_read: [README.md, skills/issue/SKILL.md, skills/fix/SKILL.md, internal/tick/ci.go, internal/tick/engine.go, internal/forge/forge.go, internal/runner/usagelimit.go, internal/runner/runner.go]
---
A Go supervisor that runs a coding-agent CLI unattended against GitHub issues: label-driven state machine, one worktree and Compose environment per run, and the supervisor (not the agent) watches CI, merges, and dispatches fix runs.

## Items

### 1. technique: The agent stops once its PR is open; the supervisor polls checks at one API call per tick, merges on green without an agent, and on red starts a fresh fix agent with the failing checks named, up to fixAttempts (3) before marking blocked.
file: `internal/tick/ci.go`
> // Waiting on checks used to be the agent's step 8: it sat in `gh pr checks
> // --watch` for ten or twenty minutes, holding a slot and a model session to do
> // nothing but poll. Here the same wait costs one API call per tick. It also
> // removes the step an agent is most likely to get wrong — the one run that
> // reached this point backgrounded the wait and ended its turn, leaving a
> // finished pull request that nothing would ever merge.
> //
> // Green lands without an agent at all. Red is the only case that needs one, and
> // it gets a fresh one with the failure already in hand.
file: `README.md`
> # How many times an agent is sent at failing checks before the issue is
>   # blocked and the branch left for a human.
>   fixAttempts: 3

### 2. technique: Every comment the agent posts carries an invisible HTML marker, and comments with it are ignored when looking for new instructions, because the agent posts through the operator's own credentials and would otherwise answer itself in a loop.
file: `internal/forge/forge.go`
> // This exists because the agent speaks through the operator's own `gh`
> // credentials, so its comments are authored by the configured user and an
> // author filter cannot tell them apart. Without the marker the system answers
> // its own question, reads that answer as a fresh instruction, and runs again —
> // a loop that spends plan capacity until someone notices.
file: `internal/forge/forge.go`
> const AgentMarker = "<!-- claudeflow:agent -->"

### 3. technique: Usage-limit refusals are told apart from work failures by matching regexes only against what the CLI itself said (final result event, rejected rate-limit event, non-JSON stderr lines), not tool output; a hit pauses dispatch for rateLimitBackoff (1h) and re-queues the issue.
file: `internal/runner/usagelimit.go`
> // A transcript is an event stream holding every file the agent read and every
> // command it ran, so matching all of it would call a run limited for reading a
> // test log that mentions one, or this file. What the CLI says on its own
> // account is its closing result, a rate limit event that was refused, and any
> // line that is not an event at all, which is where stderr lands.
file: `internal/tick/engine.go`
> // Not the issue's fault and not a code problem: put it back in the
> 		// queue rather than spending the operator's remaining capacity.
file: `README.md`
> # capacity is shared with the operator's own sessions, so a run that retries
>   # straight into a limit takes capacity from the person it is working for.
>   rateLimitBackoff: 1h

### 4. technique: A run that exits still holding the working label (crash, wall-clock timeout, restart) is marked blocked with its transcript link, not retried, on the reasoning that an unexplained death usually repeats and wastes a slot.
file: `internal/tick/engine.go`
> // The agent normally resolves itself. A run still carrying the working label
> // crashed, hit its wall clock, or the machine restarted — none of which is a
> // reason to retry unattended, because a run that died for an unknown reason
> // will usually die the same way and eat a slot each time.

### 5. technique: Merge gating treats absent checks as failed: zero reported checks is never green, and a required check that is missing counts as not passed, so an agent's PR cannot land before CI is scheduled.
file: `internal/tick/ci.go`
> // No checks yet is not evidence of anything. In particular it is not
> 		// "green": a merge here would land before CI was ever scheduled.
file: `internal/forge/forge.go`
> // A required check that is absent counts as not passed: an absent check and a
> // failed one are the same answer to "may this merge".

### 6. instance: The unattended-run skill tells the agent it has no second turn (never background a long command and end), to post its plan first, to ask instead of guess in one comment with a proposed default, and to always stop for sign-off on schema migrations. (unmeasured)
file: `skills/issue/SKILL.md`
> So **never start something long and then end your turn.** Not `verify` in the
> background, not a CI wait, not "I'll pick this up when it reports back" — there
> is no when. Block on it in the foreground, however long it takes.
file: `skills/issue/SKILL.md`
> **Where anything is genuinely unclear, ask on the issue and stop.** Your work
> merges without anyone reading it first, so a guess does not get caught — it
> ships. A question costs the user a sentence; a wrong assumption costs them a
> revert.
file: `skills/issue/SKILL.md`
> - **Propose a default** — "I will do X unless you say otherwise" — so the
>   cheapest possible reply is "yes".

### 7. instance: The fix-run skill forbids making checks green by weakening them and asks the agent to classify setup-step failures as infrastructure and stop rather than edit code. (unmeasured)
file: `skills/fix/SKILL.md`
> **Fix the failure, not the check.** Deleting an assertion, loosening a type,
> skipping a test or suppressing a lint rule makes the check green and the
> problem invisible, which is worse than red. If the check itself is wrong, say
> so on the issue and stop.
file: `skills/fix/SKILL.md`
> A failure
> in job setup means no project code ran, so it is never your diff — that is
> infrastructure, and the right response is to say so and stop, not to change
> code until something moves.
