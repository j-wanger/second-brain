---
repo: umputun__revdiff
url: https://github.com/umputun/revdiff
commit: 005f319f9c579e740315977216cb47e7b9153e48
studied: 2026-11-16
files_read: [README.md, .claude/rules/gotchas.md, .claude-plugin/skills/revdiff/SKILL.md, plugins/revdiff-planning/README.md, plugins/revdiff-planning/hooks/hooks.json, plugins/revdiff-planning/scripts/plan-review-hook.py, docs/plans/completed/20260521-exit-code-on-annotations.md, app/revdiff/config.go]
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
