---
repo: umputun__revdiff
url: https://github.com/umputun/revdiff
commit: 005f319f9c579e740315977216cb47e7b9153e48
studied: 2026-11-16
files_read: [README.md, .claude/rules/gotchas.md, .claude-plugin/skills/revdiff/SKILL.md, plugins/revdiff-planning/README.md, plugins/revdiff-planning/hooks/hooks.json, plugins/revdiff-planning/scripts/plan-review-hook.py, docs/plans/completed/20260521-exit-code-on-annotations.md, app/revdiff/config.go, CLAUDE.md, .revmux/profile.md, CHANGELOG.md, docs/ARCHITECTURE.md, plugins/codex/skills/revdiff-plan/SKILL.md, plugins/codex/skills/revdiff/SKILL.md, plugins/revdiff-planning/hooks/codex-hooks.json, plugins/revdiff-planning/scripts/codex-plan-review-hook.py, .claude-plugin/skills/revdiff/references/usage.md, docs/plans/completed/20260715-signal-safe-annotation-save.md, docs/plans/completed/20260702-in-session-annotation-flush.md, docs/plans/completed/20260526-pi-revdiff-claude-workflow.md, docs/plans/completed/20260406-review-findings.md, docs/plans/completed/2026-04-27-preload-annotations.md, docs/plans/completed/20260408-review-history.md, docs/plans/completed/20260409-codex-plugin.md, plugins/opencode/README.md, plugins/opencode/v2/claims.ts, plugins/opencode/v2/tui.ts, app/revdiff/main.go, app/annotation/store.go, app/revdiff/annotations_load.go]
deepened: 2026-11-16
---
A terminal diff/file review TUI that returns line-anchored human annotations on stdout, with plugins that put it into coding agents' review and plan-approval loops.

## Items

### 1. technique: Human plan gate as a PreToolUse hook on ExitPlanMode: the plan opens in a review TUI; any line annotations become the deny reason telling the agent to revise and resubmit; no annotations passes through to normal approval.
file: `plugins/revdiff-planning/hooks/hooks.json`
>         "matcher": "ExitPlanMode",
file: `plugins/revdiff-planning/scripts/plan-review-hook.py`
> returns PreToolUse hook JSON response with permissionDecision:
>   - "ask"  → no changes/annotations, proceed to normal confirmation
>   - "deny" → feedback found, sent as denial reason
file: `plugins/revdiff-planning/scripts/plan-review-hook.py`
>             "user reviewed the plan in revdiff and added annotations. "
>             "each annotation references a specific line and contains the user's feedback.\n\n"
>             f"{annotations}\n\n"
>             "adjust the plan to address each annotation, then call ExitPlanMode again.\n\n"

### 2. technique: Rolling plan review: each deny reason tells the agent to put a marker naming the previous plan snapshot on line 1 of its revision, so the reviewer sees only the diff; if the agent drops it, review falls back to the full plan and the next deny re-issues the contract.
file: `plugins/revdiff-planning/scripts/plan-review-hook.py`
>             "IMPORTANT: the very first line of your revised plan MUST be exactly the "
>             "marker below. Do NOT substitute any other plan-rev-*.md path you may have "
>             "seen earlier in this conversation — older markers belong to unrelated "
>             "planning tasks, and pointing at them would compare your revision against "
>             "the wrong baseline.\n"
>             f"<!-- previous revision: {new_snap} -->\n"
file: `plugins/revdiff-planning/README.md`
> **Agent-discipline failure mode.** The chain assumes the agent prepends the marker on every revised plan. If it forgets — context truncation, model swap, tool drift — the hook treats the revision as a fresh v1 and falls back to `--only`. The user sees the full file again for that round but the loop self-heals: the deny reason re-issues the marker contract every time, so the next round resumes the rolling compare. Failure is recoverable, never fatal.

### 3. technique: The review hook fails open and says so: if the review UI cannot launch, it returns "ask" with a message that the plan was not reviewed, rather than reporting a clean review or blocking the agent.
file: `plugins/revdiff-planning/scripts/plan-review-hook.py`
>     if result.returncode not in SUCCESS_CODES:
>         new_snap.unlink(missing_ok=True)
>         make_response(
>             "ask",
>             f"plan review launcher exited {result.returncode}; plan not reviewed this round",
>         )

### 4. technique: Distinct exit status for agent callers: an opt-in flag makes the tool exit 10 when annotations were produced (0 none, 1 error), and bundled launchers set it so agents can tell feedback from failure without parsing output.
file: `app/revdiff/config.go`
> 	ExitCodeOnAnnotations bool     `long:"exit-code-on-annotations" ini-name:"exit-code-on-annotations" env:"REVDIFF_EXIT_CODE_ON_ANNOTATIONS" description:"exit 10 when annotations are produced"`
file: `docs/plans/completed/20260521-exit-code-on-annotations.md`
> - Add an opt-in revdiff exit status for automation: `0` means no annotations, `10` means annotations were produced, and `1` remains for real errors.

### 5. instance: The agent skill splits human review comments by a lexical rule: "??" or a leading explain/what is/how does marks an explanation request answered in a markdown view loop; everything else is a code-change directive that goes through plan mode first (unmeasured).
file: `.claude-plugin/skills/revdiff/SKILL.md`
> **Explanation requests** — annotation matches either rule (case-insensitive):
> - contains two or more consecutive question marks anywhere in the text (`??`, `???`, etc.) — a language-neutral shortcut for "please explain"
> - OR starts with one of: `explain`, `remind`, `describe`, `what is`, `what are`, `how does`, `how do`, `clarify`
file: `.claude-plugin/skills/revdiff/SKILL.md`
> **Code-change directives** — everything else. These are instructions to modify code.

### 6. instance: Long blocking human-in-the-loop tool calls are made timeout-safe: the agent is told not to background or retry the launcher, and on timeout to read the atomically written output file or durable history instead (unmeasured).
file: `.claude-plugin/skills/revdiff/SKILL.md`
> If the bash tool instead reports a timeout (on Claude Code the task keeps running in the background after the 10-minute cap; on other harnesses it may be killed outright), only the launcher process died, but revdiff itself is still open in the overlay and no annotations are lost: revdiff writes them to disk the moment the user quits, and `O` flushes them any time. Do NOT retry the launcher. Use the fallback:

### 7. instance: Hook launcher overrides are allowed only from the user's plugin data dir, never the project, because a repo-controlled executable layer would let an untrusted repo run code on routine agent actions (unmeasured).
file: `plugins/revdiff-planning/README.md`
> There is no project-level (`.claude/...` or `.codex/...`) override layer by design: the hook fires automatically in repositories opened by the runtime, and a repo-controlled executable layer would let an untrusted repo run arbitrary code on routine agent actions without per-repo opt-in.

### 8. instance: A repo ships a review profile for automated code reviewers: failure classes ranked by seriousness, blast radius, a reporting bar, conditions to check before calling a class noise, and deliberate conventions that are not defects (unmeasured).
file: `.revmux/profile.md`
> ## Reporting bar
>
> Calibrate to a personal developer tool rather than a production service. Worth reporting:
file: `.revmux/profile.md`
> Three classes are noise only once their condition is checked, so check it rather than assuming:
file: `.revmux/profile.md`
> - deviation from a documented rule in `CLAUDE.md` or `.claude/rules/gotchas.md`. Those files record
>   decisions that were paid for, and re-deriving one is the expensive mistake

### 9. instance: Agent skill text must teach when to use each option, not only that it exists; reference docs listing a flag do not make agents pass it, so every new CLI flag needs a SKILL.md entry (unmeasured).
file: `CLAUDE.md`
> - **Adding a new CLI flag requires SKILL.md updates, not just reference docs.** `references/config.md` and `references/usage.md` document the flag's *existence*; `SKILL.md` teaches AI agents *when* to pass it during automatic launches (e.g. "pass `--untracked` when the recent change likely created new untracked files"). Without a SKILL.md entry, AI agents using the plugin will not know to pass the flag even though it's documented.

### 10. technique: The agent-facing output is written only on a deliberate human handoff: a signal-killed review saves to a history file only, never the output the agent reads, and a load error with no annotations returns an error so empty output never reads as a clean review.
file: `app/revdiff/main.go`
> // safety-net save always runs; a signal-driven exit (r.signaled) stops there —
> // history only, never the -o handoff — while a graceful exit also writes the
> // annotation output.
> // A failed file-list load with no annotations returns the load error, so callers
> // never read an exit 0 with empty output as a clean review.
file: `docs/plans/completed/20260715-signal-safe-annotation-save.md`
> This preserves the two existing invariants (the `-o` output is a deliberate "ready" handoff written only on `O`/graceful-quit; `Q` discard saves nothing) while making sure an abrupt disconnect no longer drops work.

### 11. technique: Human feedback a running agent may read mid-session is written atomically (temp file plus rename), so the agent never reads a truncated file; this enables an open review tab where the human flushes notes to the agent without quitting.
file: `app/annotation/store.go`
> // WriteFile writes FormatOutput to path atomically (temp file + rename, mode
> // 0o600) and returns the exact snapshot written, so a concurrent reader sees
> // either the old or the new complete file, never a truncated one.
file: `docs/plans/completed/20260702-in-session-annotation-flush.md`
> - Add an `O` key that writes the current review annotations to the configured `--output` file **without exiting** revdiff (issue #248), enabling a permanently-open review tab: annotate → `O` flush → hand file to an AI agent → `R` reload → continue in the same session.

### 12. technique: Agent-produced review comments are loaded into the human review UI in the same format the UI emits, anchored to diff lines; comments whose file or line is not in the diff are dropped with a warning, and the human-curated set goes back to the agent.
file: `.claude-plugin/skills/revdiff/SKILL.md`
> When the user asks to open an in-session review in revdiff (the conversation already contains review comments produced earlier in the session), write those comments to a temp file (e.g. `/tmp/revdiff-review-XXXXXX.md`) using the format documented in `references/usage.md` ("Output Format" section), then run the normal launcher flow (Step 1 ref detection, Step 2 invocation) with `--annotations=<temp-path>` appended. Step 3 onward handles the curated annotations as usual.
file: `app/revdiff/annotations_load.go`
> 			p.warnf("warning: --annotations: %s:%d (%s) not in diff, dropping\n", a.File, a.Line, a.Type)

### 13. instance: A human review that ends with no comments is not approval: the agent skills state that an empty result does not authorize further changes or implementation, and prior explicit instructions still govern (unmeasured).
file: `.claude-plugin/skills/revdiff/SKILL.md`
> When the script produces no output, no annotations were captured. Inform the user and stop the review workflow. This result alone does not authorize further mutations. Prior explicit user instructions still apply.
file: `plugins/codex/skills/revdiff/SKILL.md`
> When the script produces no output, no annotations were captured. Inform the user and stop the review workflow. This result alone does not authorize further mutations. Prior explicit user instructions still apply.

### 14. technique: Plan feedback carries the exact reviewed plan as a line-numbered snapshot, since the temp file is deleted; the feedback is dropped if a newer plan replaced the one reviewed, and only root sessions (no parent, i.e. not subagents) get automatic review.
file: `plugins/opencode/v2/tui.ts`
>           if (latest?.messageID !== plan.messageID)
>             throw new Error("The reviewed plan changed.");
file: `plugins/opencode/v2/tui.ts`
>                 "The temporary plan file named in the annotations has already been deleted. Do not try to read that path. Use the exact reviewed snapshot below: annotation line numbers refer to these original lines, including blank lines. The numbered prefixes are not part of the plan.",
file: `plugins/opencode/v2/tui.ts`
>       if (
>         session.parentID ||
>         session.agent !== "plan" ||
>         session.outcome !== "succeeded"
>       )
>         return;

### 15. technique: When several client processes receive the same agent event, at most one opens the human review: each tries to create a marker file named by the SHA-256 of the event id with exclusive create; markers older than one day are pruned.
file: `plugins/opencode/v2/claims.ts`
>     const key = createHash("sha256").update(eventID).digest("hex");
>     let marker;
>     try {
>       marker = await open(
>         path.join(this.directory, `event-${key}.claim`),
>         "wx",
>         0o600,
>       );
file: `plugins/opencode/v2/claims.ts`
>     const cutoff = Date.now() - 24 * 60 * 60 * 1_000;

### 16. instance: Implementation plans written for agent executors carry hard code-quality rules and a per-task gate (formatter, lint, race tests, grep checks for rule violations) that must pass before a checkbox is marked complete (unmeasured).
file: `docs/plans/completed/20260715-signal-safe-annotation-save.md`
> These rules supplement project CLAUDE.md and are NOT optional. They are the gate for marking any task complete. If a rule is violated, the task is not done — refactor, re-test, then mark complete.
file: `docs/plans/completed/20260526-pi-revdiff-claude-workflow.md`
> If a previous task shipped a violation (spotted later by user, reviewer, or yourself): fix it in the next commit BEFORE starting the next task. Do not let violations accumulate.
