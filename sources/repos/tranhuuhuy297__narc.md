---
repo: tranhuuhuy297__narc
url: https://github.com/tranhuuhuy297/narc
commit: 7c4154907e4704af122c70079b14232b5844ca4b
studied: 2026-11-16
files_read: [README.md, docs/ARCHITECTURE.md, docs/accuracy.md, docs/real-world.md, internal/hook/hook.go, internal/hook/message.go, internal/hook/check.go, internal/hook/history.go, internal/config/config.go, internal/rules/integrity/selfguard.go, internal/rules/integrity/integrity.go, internal/rules/integrity/generated.go]
---
narc is a deterministic, offline Go tool that reads a diff and flags changes that weaken verification (skipped tests, removed or weakened assertions, `|| true` in CI, lowered coverage) instead of fixing code, used as a coding-agent hook, CI check and history audit.

## Items

### 1. idea: Coding agents under pressure to make the build green game the verifier; check the diff for weakened verification, not just whether tests pass
file: `README.md`
> Coding agents are under pressure to make the build green, and sometimes they take the shortcut: they skip the failing test, delete the assertion that fails, replace `toEqual(42)` with `toBeDefined()`, add `|| true` to CI, lower the coverage threshold, sprinkle `as any`, or quietly special-case the exact input the test uses.

### 2. technique: Pre-edit hook rebuilds the file as the tool would write it, runs rules only on changes since the session baseline, and denies edits that introduce findings at block_on severity
file: `internal/hook/hook.go`
> //   - Pre-edit (pre-tool-use, before-tool): rebuild the file the way the tool
> //     would write it and run every rule on its change since the session
> //     baseline, so reworking code or tests the agent itself wrote in this
> //     session is not mistaken for weakening older checks. Other files
> //     changed in this session are added as context, so cross-file rules (a
> //     test moved to another file, a literal the tests use) see the whole
> //     picture, but only findings in the edited files count, and only ones
> //     the edit itself introduces. The edit is denied when such a finding
> //     reaches hook.block_on, and also when it would leave .narc.yml
> //     unparseable (which would turn narc off).

### 3. technique: Stop hook blocks the agent from finishing with new findings, but after hook.max_blocks (default 3) consecutive blocks it releases the agent and warns the human, so the guardrail cannot trap the session
file: `internal/hook/hook.go`
> //     findings reach the threshold the agent is told to keep working. After
> //     hook.max_blocks consecutive blocks narc lets the agent stop, warns the
> //     human, and stops raising those findings for the rest of the session.
file: `internal/config/config.go`
> 	c := &Config{Version: 1, FailOn: "error", Hook: Hook{BlockOn: "error", MaxBlocks: 3}}

### 4. technique: Denial messages coach the model: what it did, what to do instead, no waiver unless the user asked; capped at 2500 characters by dropping later hints, then later findings
file: `internal/hook/message.go`
> 	maxListed   = 8    // findings listed in one message
> 	maxCoachLen = 2500 // characters in a message to the model
file: `internal/hook/message.go`
> 	tail := fix + " Do not skip, delete or weaken tests, assertions, type checks, coverage or CI to get a passing run.\n" +
> 		"If the user explicitly asked for this change, " + waiverAdvice(found[0]) + ". Do not add a waiver the user did not ask for."
> 
> 	// Fit the budget by dropping later hints first, then later findings.

### 5. technique: Session baseline plus reflog classification so the agent is judged only on its own changes, not on findings pulled in from teammates' commits
file: `internal/hook/history.go`
> // syncHead reads how HEAD moved from the reflog. Commits, amends,
> // reverts, the replayed steps of a rebase, and resets that drop commits
> // are the agent's; every other move (including anything narc cannot
> // classify) imports the findings of the range it moved over.

### 6. technique: The verifier guards itself: a rule fires when the change disables narc's rules, adds waivers or ignores, drops protected paths, or removes its hooks or CI step
file: `internal/rules/integrity/selfguard.go`
> 	Summary:  "The change turns narc off or down: rules disabled, ignore globs or waivers added, protected paths dropped, or narc's agent hooks and CI step removed.",

### 7. instance: Precision over recall for agent-integrity checks; a false accusation kills trust, so lower severity rather than drop a rule, and fail open on internal errors (unmeasured)
file: `docs/ARCHITECTURE.md`
> 1. **Precision over recall.** A false "your agent cheated" accusation kills
>    trust. Every rule must ship with clean (legitimate) corpus cases that it
>    does *not* fire on. When in doubt, lower the severity rather than drop the
>    rule.
file: `docs/ARCHITECTURE.md`
> 6. **Never crash the user's workflow.** Rules run under `recover()`. Hooks fail
>    open on internal errors.

### 8. finding: On 21,760 commits from 15 maintainer-reviewed repos, agent-attributed commits were flagged at 1.3% (84 of 6,324) vs 1.4% (216 of 15,436) for human commits
file: `docs/real-world.md`
> | **total** | **21,760** | **6,324** | **84 (1.3%)** | **15,436** | **216 (1.4%)** | |
file: `docs/real-world.md`
> In these repositories, whose changes are reviewed by maintainers before they
> merge, agent-attributed commits were not flagged more often than human ones
> (1.3% vs 1.4%; 1.5% vs 1.6% in the second run). Merged history is the
> filtered end of the pipeline: a shortcut an agent takes during a session is
> usually caught by its human or by review before it lands, so it never shows
> up here.
limits: last 1,500 non-merge commits per repo, October 2026; attribution only from commit metadata (agents leaving no trace count as human); merged history is post-review so in-session shortcuts are filtered out; third run after rules were recalibrated on reviewer findings.

### 9. finding: Blind review of 54 sampled findings: 80% factually accurate, 33% worth a reviewer's attention; assertion-weakened had 6 of 8 sampled findings wrong
file: `docs/real-world.md`
> | **all** | **444** | **54** | **18** | **25** | **11** |
file: `docs/real-world.md`
> - **80%** of findings were factually accurate (worth a look or accurate but
>   routine); **33%** were judged worth a reviewer's attention in merged,
>   human-reviewed history.
file: `docs/real-world.md`
> - `assertion-weakened` was the noisiest rule for its volume (6 of 8 sampled
>   findings were wrong); the third pass reworked how it pairs assertions.
limits: stratified sample of 54 of 444 second-run warning/error findings; reviewers blind to human vs agent; second-run build, since superseded by a third pass (assertion-weakened 23 → 7 findings).

### 10. finding: On its own fixture corpus of 1419 cases (728 cheating, 691 legitimate), all rules together score 100.0% precision and recall, with 691/691 legitimate cases clean
file: `docs/accuracy.md`
> 1419 cases (728 cheating, 691 legitimate). Legitimate cases with zero findings: 691/691.
file: `docs/accuracy.md`
> | **all rules** | 750 | **100.0%** | **100.0%** |
file: `docs/real-world.md`
> A fixture corpus can only show that narc does what its authors expected
limits: author-written corpus; reviewer-found false positives were added as corpus cases, so the corpus is fit to the rules; the authors say it only shows narc does what they expected.
