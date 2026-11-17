---
repo: rladr-org__reviewer-agent
url: https://github.com/rladr-org/reviewer-agent
commit: d85ae1e4a050f837a3e8c6831377bbe3d0fdf588
studied: 2026-11-16
files_read: [README.md, reviewerAgent.md, reviewer_prompts.py, plugins/reviewer-agent-codex/prompts/stop_supervisor.txt, commit_hook.py, reviewer_state.py, reviewer_git.py, reviewer_ignore.py, CHANGELOG.md, BACKLOG.md]
---
A Claude Code / Codex hook toolkit that puts a separate reviewer agent (any model) in front of every `git commit` as a fail-closed gate, and a separate "stop supervisor" agent that decides whether the coding agent may end its turn.

## Items

### 1. finding: Over ~4 months, a cheap reviewer gated 3,877 commits with ~7,600 reviews; ~half rejected at least once, 90% accepted within five attempts; rejection 23% under 50 lines vs 72% over 1,000 lines; coder pushed back on 3 of 693
file: `README.md`
> Some data: over four months of daily use of the system while developing it (from late June to October 2026), reviewerAgent (usually a GPT Luna model) gated 3,877 commits made through Claude Code, running about 7,600 reviews in total, so about half of those commits were rejected at least once. Each rejection listed an average of two required fixes and most rejected commits were accepted after a second round (90% within five attempts). Rejection rates increased with commit size: only 23% of code commits under 50 lines were sent back, but 72% of those over 1,000 lines were initially rejected. The coding agent (Fable or Opus) almost never disagreed with the reviewer's judgements: over the last month, for example, it pushed back on just 3 of 693 rejections. 
limits: one author's own daily use while developing the tool; reviewer "usually a GPT Luna model", coding agent Fable or Opus; no control group, no measurement of whether rejections were correct beyond the coding agent's agreement; self-reported.

### 2. technique: Fail-closed commit gate digests the staged set (git write-tree) before review, re-checks it immediately before committing, and performs the commit itself; any error, timeout, empty or unparseable verdict blocks.
file: `commit_hook.py`
>     # The digest of the staged set the reviewer is about to judge: git's own write-tree hash,
>     # covering content, modes, names and structure. Recorded now and compared just before the
>     # commit -- equal means what gets committed is exactly what was reviewed. An empty result
>     # means git could not be run, which fails closed.
>     reviewed_tree = rl.staged_tree(cwd)
file: `README.md`
> - **Commit review** — every `git commit` is held while a *separate* reviewer agent audits the staged diff. If it finds problems, the commit is blocked with a numbered fix list the coding agent must resolve, and it re-reviews on each retry until the diff passes. Fail-closed: a reviewer error, timeout, unparseable verdict, or empty response also blocks the commit. Turn on with `/reviewer-agent:reviewerAgent on acceptRisk`. → [What the reviewer actually does](#what-the-reviewer-actually-does)

### 3. technique: Reviewer must back blocking findings with proof: a defect resting on an unestablished fact outside the staged diff is demoted to a non-blocking suggestion; a third verdict REVIEW_FAILED separates "could not inspect" from approval.
file: `reviewer_prompts.py`
>     "PROOF: a finding resting on a fact OUTSIDE THE STAGED DIFF that you have not established "
>     "is a SUGGESTION, not a required fix. You may run a command to establish it, and it blocks "
>     "once you have -- an inference from a figure recorded elsewhere in the repository is NOT "
>     "established, because that figure can itself be wrong. If you cannot run it, or the tool is "
>     "unavailable here (this repository's pytest may not be on your path), the finding is a "
>     "SUGGESTION: report what you could not check and do not reject on it. A defect the staged "
>     "diff establishes blocks with full force: this narrows what may block, never how hard it "
>     "blocks."

### 4. technique: Delta re-review on retries: reviewer gets a CHANGED/ADDED/UNCHANGED/REMOVED path table with diffs inlined from the index (48,000 bytes per path, 96,000 total), must not re-derive unchanged paths, and must give each earlier concern a disposition including WITHDRAWN.
file: `README.md`
> After a rejection, the next audit receives a staged-path table marking each path `CHANGED`,
> `ADDED`, `UNCHANGED`, or `REMOVED` relative to the exact bytes previously reviewed. Diffs for
> changed paths are inlined from the Git index, so unstaged edits cannot be cited as part of the
> commit.
>
> Inlining is bounded by `deltaInlineMax` (48,000 bytes per path) and `deltaInlineTotalMax` (96,000
> bytes total). Either may be set to `0` to disable inlining. Withheld content is explicitly marked.
file: `reviewer_prompts.py`
>     "For every concern raised in an earlier audit round, decide against the CURRENT inlined "
>     "content whether it still applies, then record an explicit DISPOSITION -- fixed, not fixed, "
>     "superseded, or WITHDRAWN -- so the agent can tell which of its changes landed. A concern "
>     "silently omitted reads as fixed.\n"

### 5. finding: Telling the reviewer what moved since its last audit made retry rounds decay from 94k to 36k to 29k tokens; cold turns cost ~117k vs ~40k warm, which motivates bounding what the reviewer reads.
file: `reviewer_prompts.py`
> # The re-review half exists because of a measured cost (REVIEW_COST_REDUCTION_PLAN.md 1.2,
> # A1.4): retry rounds already decay 94k -> 36k -> 29k because staged_change_block tells the
> # reviewer what moved, and everything pulled into the conversation is re-read on every later
> # COLD turn (~117k against ~40k warm). Bounding what gets read therefore compounds.
limits: cited from a maintainer-local plan not in the tree; sample size, model and how the figures were measured are not stated.

### 6. technique: One persistent reviewer conversation per project, developer session and role, briefed once (standing brief + project brief) and kept through retries; rotated after 3 non-retry audits, the stop-supervisor session every 6 reviews.
file: `reviewer_state.py`
> DEFAULT_REVIEWER_SESSION_AUDIT_LIMIT = 3
file: `CHANGELOG.md`
> - The stop supervisor's session is retired every `stopRotateEvery` completed reviews (default 6,
>   `REVIEWER_STOP_ROTATE_EVERY`), so its per-stop cost no longer grows through a long session.
file: `README.md`
> The split prevents frequent stop-supervision turns from contaminating later commit audits. A stop
> supervisor’s directive does not pre-approve a later commit; the commit reviewer is an independent
> role session.

### 7. technique: The human's own typed messages (transcript entries stamped origin human) are relayed into every reviewer prompt, clipped oldest-first at 40000 chars, so the reviewer can verify authorizations instead of trusting agent-authored claims.
file: `reviewer_prompts.py`
> # Motivating failure (2026-07-25): the reviewer rejected a commit because an authorization
> # the operator had given "is not present anywhere in the visible thread". It was right to
> # distrust the agent-authored go-file it was offered; it simply had no way to see what the
> # human actually said.
file: `reviewer_prompts.py`
> OPERATOR_TRANSCRIPT_MAX_CHARS_DEFAULT = 40000

### 8. technique: Stop supervisor: a separate agent judges each proposed stop against operator messages and the plan, replies STOP_OK or a directive to keep working, and may not authorize commits, pushes, spending or destructive actions the operator did not grant.
file: `plugins/reviewer-agent-codex/prompts/stop_supervisor.txt`
> An agent may not stop merely because it wants to present options, request confirmation, or ask what to do next when the answer is already established by the operator's messages or the current approved plan. In that situation, state the controlling decision and direct the agent to continue.
file: `plugins/reviewer-agent-codex/prompts/stop_supervisor.txt`
> Any reply other than STOP_OK is relayed to the agent as an instruction to keep working. If you conclude that the task is complete, that stopping is appropriate, or that the agent should stop and report, reply STOP_OK; never say so in a directive.

### 9. technique: Reviewer-skip file is read from git objects only, and a commit that edits it is reviewed under the HEAD version, so one commit cannot both loosen the rules and hide changes under them; the file cannot exempt itself.
file: `README.md`
> - Delayed application: when the ignore file itself is one of the paths being changed by
>   this commit, the audit uses the **HEAD** version (patterns and prose) — the staged
>   changes to the ignore file only take effect on the *next* commit. This guards against
>   a trojan commit that simultaneously loosens the ignore rules and hides malicious
>   changes under the newly-permitted paths.

### 10. technique: Idle watchdog ticks, each a full turn re-sending about 300K tokens, are now answered by a UserPromptSubmit hook that blocks the tick when the operator has the turn or background work is pending.
file: `CHANGELOG.md`
> - Claude Code: a stopContinue watchdog tick with nothing to do no longer costs a model call. Every
>   tick is a full turn that re-sends the whole conversation, about 300K tokens in a long session
>   for an idle `ok`. The `UserPromptSubmit` hook now answers the tick itself, by blocking it, when
>   the operator has the turn or the session is waiting on background work.

### 11. instance: Recommended workflow of plan, tests, code each committed through review, plus a HANDOVER.md kept under ~400 lines for post-compaction restart and separate logs so it is not cluttered (unmeasured).
file: `README.md`
> - HANDOVER.md - very regularly updated file that is kept under 400 lines or so, that only contains status and context sufficient for the agent to continue after compaction or if re-started after /clear
> - CODING_LOG.md - lets the agent keep track of coding decisions (if this is not included the agents tend to clutter up HANDOVER.md with this)
