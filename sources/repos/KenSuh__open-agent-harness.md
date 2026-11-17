---
repo: KenSuh__open-agent-harness
url: https://github.com/KenSuh/open-agent-harness
commit: 63b11845cf4ee28ce77e5219838135ec437ab29d
studied: 2026-11-16
files_read: [README.md, docs/concepts.md, docs/eval.md, src/oah/review/snapshot.py, src/oah/review/rounds.py, src/oah/review/authors.py, src/oah/intent.py, src/oah/lease.py, src/oah/hook_stop.py, src/oah/hook_session_start.py, src/oah/gates_cli.py, src/oah/unlazy.py, src/oah/engines/effort.py, src/oah/eval/grade.py, src/oah/eval/workspace.py, src/oah/wiki/base.py]
---
A CLI harness around Claude Code (implementer) and Codex CLI (reviewer) that wraps each task in an intent packet, path leases, evidence gates, a cross-engine review/correction loop, a project wiki and a guarded landing step, plus a preregistered eval tool for replaying real cases.

## Items

### 1. technique: The reviewer works in a fresh clone of the committed head with every agent instruction file (AGENTS.md, CLAUDE.md, .claude, .codex, .agents) stripped at any depth and any letter case, so the implementer's guidance cannot steer the review
file: `src/oah/review/snapshot.py`
> STRIPPED_FILES = ("AGENTS.md", "AGENTS.override.md", "CLAUDE.md", "CLAUDE.local.md")
> STRIPPED_DIRS = (".claude", ".codex", ".agents")
file: `src/oah/review/snapshot.py`
> deletes every tracked agent instruction path from the working tree: files named like `STRIPPED_FILES`
> and everything under folders named like `STRIPPED_DIRS`, at any depth and in any letter case (a
> case-insensitive file system loads `agents.md` as `AGENTS.md`).
file: `docs/concepts.md`
> and echoes a canary token from it. The canary proves only that it
>   could read the snapshot, and the receipt says no more than that.

### 2. technique: Review/correct loop has no fixed round count; it converges when only P2/P3 findings remain and stops for a human decision when a blocking finding repeats a class a previous correction already tried, needs a non-local fix, or lies outside the task scope
file: `src/oah/review/rounds.py`
>                 reasons.append(f"{finding.finding_id} repeats {ref.finding_id} of class {ref.class_id}, which "
>                                f"{_tries(tried)} already tried to fix")
file: `src/oah/review/rounds.py`
>         if finding.fix_kind != "local":
>             reasons.append(f"{finding.finding_id} needs a {finding.fix_kind} change")
>         if not finding.in_scope:
>             reasons.append(f"{finding.finding_id}'s fix lies outside the task scope")
>     if reasons:
>         return Decision("needs-decision", "; ".join(reasons), (), tuple(new_instances))
file: `docs/concepts.md`
> - **There is no fixed number of rounds.** Rounds continue while each brings new findings in scope. A round that
>   approves, or reports only P2 and P3 findings, ends the series; the follow-ups are recorded.

### 3. technique: The accepted intent travels byte for byte to every worker with a recorded digest; every return must carry one `INTENT <id>@r<n> <digest>` line and one `AC<n>: met|unmet|deferred — <evidence>` line per success condition, checked mechanically
file: `src/oah/intent.py`
> _INTENT_LINE = re.compile(r"INTENT (\S+)@r([1-9][0-9]*) (sha256:[0-9a-f]{64})")
> _AC_LINE = re.compile(r"(AC[1-9][0-9]*): (met|unmet|deferred) (?:—|--) (\S.*)")
file: `docs/concepts.md`
> The intent travels **byte for byte** to every stage, worker and reviewer, and its digest is recorded.

### 4. technique: "Done" is a ledger of gates (CHECK command + EXPECT output) whose evidence is bound to inputs and rerun when they change; finish refuses unmet gates, and an opt-in Stop hook blocks the agent from ending the session while gates are unmet, released after max_blocks blocks without progress
file: `docs/concepts.md`
> "Done" is not something an agent says; it is a ledger of evidence. A **gate** is one checkable result with a
> command and the output it must produce:
file: `src/oah/hook_stop.py`
> - When an active lease governs the session's worktree, it blocks while that task's ledgers are unmet,
>   invalid or stale against the current files (the same checks as `oah finish`).
file: `src/oah/hook_stop.py`
> - A progress guard releases the stop after `max_blocks` blocks in a row with no change in gate state,
>   so the hook can never wedge a session.
file: `docs/concepts.md`
> A gate that is truly impossible is written as
>   `ABANDON: G<n> <reason>` and handed to you, never deleted.

### 5. technique: Path leases keep parallel agent sessions apart: an overlapping scope is refused naming the holder, and since a lease cannot stop writes elsewhere, finish compares the files actually changed against the scope
file: `docs/concepts.md`
>   with `OAH_LEASE_CONFLICT`, which names the holder.
file: `docs/concepts.md`
> - `oah finish` compares the files really changed since the lease started with the scope. A lease cannot stop
>   an editor from writing elsewhere, so `finish` checks what happened instead.
file: `src/oah/lease.py`
>                     raise LeaseError("OAH_LEASE_CONFLICT", f"{other.describe()}")

### 6. technique: Review receipts label independence honestly: commits carry an Agent-Engine trailer, and a review is `independent: yes` only when no commit in the range was written by the reviewer's engine; unknown authorship gives `unknown`
file: `src/oah/review/authors.py`
> `independence(engines, reviewer)` is `False` when the reviewer engine wrote any commit, `"unknown"` when any
file: `docs/concepts.md`
> A receipt says
>   `independent: yes` only when every commit in the range was written by another engine than the reviewer;
>   unknown authorship gives `unknown`, and a Codex review of a Codex correction says `no`.

### 7. technique: Requested reasoning effort is verified against what the engine reports; a lower reported effort fails the run instead of being silently accepted, and unobservable effort is recorded as unverified
file: `src/oah/engines/effort.py`
> A normalized header lower than the normalized launch effort is `OAH_EFFORT_DOWNGRADED`; no rule
file: `docs/concepts.md`
> - **Effort is verified, never lowered silently.** When Codex's header reports a lower effort than requested,
>   the run fails with `OAH_EFFORT_DOWNGRADED`. An effort that cannot be observed, such as Claude Code's, is
>   recorded as `unverified`.

### 8. technique: Agent evals are preregistered (cases, variant commands and oracle fingerprints frozen by hash) and every variant workspace is scanned before launch for oracle copies, original history or grader paths, refusing on a leak
file: `docs/eval.md`
> `oah eval run` refuses (`OAH_EVAL_PREREG_MISMATCH`) when a case folder or a variant script changed after
> preregistration.
file: `docs/eval.md`
> Before any variant starts, `oah eval run` builds a separate workspace for every variant of every case and
> scans each one. It refuses with `OAH_EVAL_ISOLATION`, naming what it found, when a workspace holds:
file: `docs/eval.md`
> **Limit:** the threat model is honest-author mistakes, with oracles physically separated in grader-only
> folders. The scan checks only the enumerated launch channels and literal folder paths. It is not a
> sandbox.

### 9. technique: Eval grading validates its own oracle: each test must fail on the starting snapshot or it is reported oracle-invalid, and findings no expected defect matches are marked needs-human-judgement, never auto-counted as false positives
file: `src/oah/eval/grade.py`
>             status = "fails" if not passed and not timed_out else (
>                 "timed out (oracle-invalid)" if timed_out else "passes (oracle-invalid)")
file: `src/oah/eval/grade.py`
> NEEDS_HUMAN = "needs-human-judgement"
file: `docs/eval.md`
> - **Unmatched findings:** listed as `needs-human-judgement`. They are **never** counted as false
>   positives automatically.

### 10. technique: A SessionStart hook injects a short entry guide (rule locations, active leases, newest wiki log entries) into each new session's context, but dispatched workers get nothing
file: `src/oah/hook_session_start.py`
> Claude Code adds what a SessionStart hook prints to the new session's context, so this prints a short
> session-entry guide: where the rules are, the repository's active leases, the newest wiki log entries
> and how to start a task. A dispatched worker (`OAH_WORKER=1`) skips any session-entry procedure, so it
> gets nothing at all and nothing is written.

### 11. technique: The project wiki is task memory with a bounded log: above 512,000 bytes the oldest whole entries roll into numbered archive files, and wiki lint only lists candidates, never deleting notes
file: `src/oah/wiki/base.py`
>     "rollover_trigger_bytes": 512_000,
file: `docs/concepts.md`
> - The log never grows without limit. Above 512,000 bytes, the oldest whole entries move to the next
>   `log_archive_NN.md`.
file: `docs/concepts.md`
> They list candidates only: no wiki command deletes or moves a note on its own.

### 12. instance: Split engines by stage, one model implements and another reviews and corrects; the author states this split is from experience, not measurement (unmeasured)
file: `README.md`
> This split comes from the author's own experience, not a measured comparison.
file: `docs/concepts.md`
> initial = "claude"
> review = "codex"
> correction = "codex"
