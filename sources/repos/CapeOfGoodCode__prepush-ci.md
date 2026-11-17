---
repo: CapeOfGoodCode__prepush-ci
url: https://github.com/CapeOfGoodCode/prepush-ci
commit: f3b751eb0369e3df7560200b250831a03e7d757a
studied: 2026-11-16
files_read: [README.md, LOOP.md, AGENTS.md, CLAUDE.md, docs/agentic-engineering.md, .claude/settings.json, .claude/hooks/guard.py, src/prepush_ci/pre_push_hook.py, src/prepush_ci/pass_cache.py, src/prepush_ci/core/run_cache.py, src/prepush_ci/core/report.py]
---
A Python CLI that runs a repository's full CI check in the pre-push hook of an AI agent's cloud session and lets pull-request CI skip commits that carry a verified trailer; the repo is also built by five scheduled agent loops and one human, whose operating contract is documented in LOOP.md.

## Items

### 1. technique: Shift the full CI check into the agent session's pre-push hook: commits made with PREPUSH_CI=full get a trailer, the hook refuses the push unless the check passes on that exact tree, and PR CI skips trailer commits.
file: `README.md`
> When `PREPUSH_CI=full` is set, a `commit-msg` hook writes the trailer `Prepush-CI: full` into each commit. The `pre-push` hook refuses to push a tip commit that carries the trailer unless the full check passes on it. A small gate in pull request CI reads the trailer of the head commit and skips the remaining jobs. The default branch ignores the trailer and runs CI in full.
file: `src/prepush_ci/pre_push_hook.py`
> """`prepush-ci hook pre-push`: a pushed commit that carries the trailer was checked before it goes."""

### 2. technique: A passing check is cached as a git ref keyed by tree and inputs, kept 30 days, so a retried push, amended message or squash of the same tree does not re-run the check.
file: `src/prepush_ci/pass_cache.py`
> """The result cache in git: a passing check is remembered as a ref under `refs/prepush-ci/results/`."""
file: `src/prepush_ci/core/run_cache.py`
> EXPIRES_AFTER = 30 * 24 * 60 * 60  # seconds
file: `README.md`
> A pass is remembered for the tree and the inputs, so a retried push, an amended message or squashed commits of the same tree do not run the check again.

### 3. technique: A result an agent session reports on the PR is labelled as self-reported: the comment says the session claims it checked the tree and that GitHub did not run the check.
file: `src/prepush_ci/core/report.py`
>         f"Result {FROM_A_SESSION}: `prepush-ci report` posted it for the tree below, "
>         "which the session says it checked. GitHub did not run the check.\n\n"

### 4. technique: A Claude Code PreToolUse hook regex-blocks agent shell commands that break repo invariants (PR merge, push to main, tag push, --no-verify, --force) with exit 2; framed as stopping slips, with hard limits server-side.
file: `.claude/hooks/guard.py`
> A safeguard for Claude Code sessions opened in this repository (it runs only when the session's
> working directory is the repository). The hard limits are server-side: the rulesets on main and on
> release tags, and the bot's token scope. This stops slips, not a determined actor. Blocked:
file: `.claude/hooks/guard.py`
>         re.compile(r"\bgit\s+(commit|push)\b[^|;&\n]*--no-verify\b"),
>         "never bypass git hooks (AGENTS.md)",

### 5. instance: Multi-agent loop factory with separated maker and checker: spec, build, verify, attack and improve loops; the verifier defaults to reject, reproduces the proof itself, and reads test results from GitHub's checks rather than the builder. (unmeasured)
file: `LOOP.md`
> | **robocop** | Verify. Reviews specs against the intent and code against the specs. Default verdict: reject. Trusts no claim: reproduces the proof itself and reads the test results from GitHub's checks, not from the builder. | review comments, labels | any commit, any push |
file: `LOOP.md`
> Maker and checker are always different loops: the loop that wrote a change never approves it.

### 6. instance: Shared state between agent loops lives only in GitHub issues, PR labels and comments; a single turn label says whose move it is; a shared STATE.md file is rejected as shared-state rot. (unmeasured)
file: `LOOP.md`
> GitHub is the only shared state: issues, pull requests and their labels. A loop never relies on memory of a previous wake for anything another loop needs to know.
file: `docs/agentic-engineering.md`
> | `STATE.md` and `loop-run-log.md` files | GitHub is the state and its history the run log. Four loops editing one file is the shared-state rot of anti-pattern 5. |

### 7. instance: Loop cost controls: exit early on idle wakes, one item per wake, a three-strikes cap that escalates to the human, a kill-switch issue label, and a fleet-wide sleep at 90% of plan usage windows. (unmeasured)
file: `LOOP.md`
> The loop runtime caps plan usage for the whole fleet (sleep at 90% of the 5-hour and weekly windows). Within that: early exit on idle wakes, one item per wake, and the three-strikes rule keep a stuck item from burning the budget.
file: `LOOP.md`
> Robocop, and only robocop, escalates its reviews: the third reject is an `ESCALATE` with `needs-human` instead.

### 8. instance: An adversarial loop attacks each change before the human sees it: 5 to 8 hypotheses about user states, 30-minute time box, each break reproducible from an empty directory and checked against main. (unmeasured)
file: `LOOP.md`
> 5. **Attack** (terminator): installs the head commit the way users will and tries to break the change, time-boxed (stop after 30 minutes): reads the diff and the spec, writes 5 to 8 hypotheses about states a user could be in that the change might not survive (existing hooks, worktrees, odd paths, interrupted runs, concurrent pushes, …), builds each state in a fresh throwaway repository and checks the result. Every break comes with a script that reproduces it from an empty directory, and is checked against `main` (a break that `main` already has is an issue, not a reason to hold this pull request).

### 9. instance: Builder agent checks its own tests by mutation: delete or invert the code serving each spec THEN clause and confirm the named test fails, adding an assertion where it does not. (unmeasured)
file: `LOOP.md`
> Writes failing tests named after the scenarios and makes them pass, running only the specs the change touches; then breaks, one at a time, what serves each THEN clause of each scenario and each case a ticked task names (delete or invert the line of code, README or test helper that serves it) and sees the test named after that scenario fail; a clause that test does not catch gets an assertion before review;

### 10. instance: Human oversight via proofs, not code: the human reads a proof readable in one minute, and a coach loop proposes rule changes only from a signal seen at least twice, never widening its own reach. (unmeasured)
file: `LOOP.md`
> The human reads proofs, never code, and reads them when deciding or sampling: a proof stands on its own **and is read in one minute**.
file: `LOOP.md`
> - **A pattern, not a case**: a proposal needs the same kind of signal at least twice, cites the evidence (links, numbers from the ledger comments), and says what it would have prevented.
