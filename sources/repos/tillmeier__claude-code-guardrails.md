---
repo: tillmeier__claude-code-guardrails
url: https://github.com/tillmeier/claude-code-guardrails
commit: d3d671917e9eb658d489e410ba9f405832d273e9
studied: 2026-11-16
files_read: [README.md, hooks/hooks.json, hooks/git-staging-guard.sh, hooks/compact-handoff-inject.sh, hooks/session-start.sh, scripts/review-backend.sh, docs/review-backend.md, docs/git-staging-safety.md]
---
A Claude Code plugin of hooks and commands: PreToolUse guards against bulk git staging and WHERE-less SQL, a compaction hand-off that re-injects work state, a session-start baseline, and a /critical-review command that runs an independent read-only reviewer on the session's diff.

## Items

### 1. technique: The code reviewer is structurally denied the task brief: the backend script has no input for author intent; the brief is applied only after the review, behind a re-read of the source.
file: `scripts/review-backend.sh`
> # There is deliberately no input for the task brief or any other statement of author intent — a
> # reviewer told what the change is "supposed" to do finds fewer real bugs (arXiv 2603.18740), so the
> # brief is applied downstream by the caller, after the review, behind a source re-read.
file: `docs/review-backend.md`
>   collapses its true-positive rate (arXiv 2603.18740: framing a change as intended/bug-free took
>   detection from 97.2 % to 3.6 % for one model; even strong models lose double digits, driven by

### 2. technique: Reviewer sandbox: `claude -p --restricted` with only Read/Grep/Glob, write and exec tools disallowed by name, no prompts, no MCP, no session persisted, and schema-bound JSON output.
file: `scripts/review-backend.sh`
>     ( cd "$REPO_ROOT" && run_backend claude -p --restricted --model "$MODEL" \
>         --tools "Read,Grep,Glob" \
>         --disallowedTools "Edit,Write,MultiEdit,NotebookEdit,Bash,WebFetch,WebSearch,Agent" \
>         --permission-mode dontAsk --permission-prompts none --no-session-persistence --strict-mcp-config \

### 3. technique: No self-review fallback: if no reviewer backend is available the command stops (exit 3, exit 4 on backend failure) instead of the author model reviewing its own diff.
file: `docs/review-backend.md`
> - **No self-review fallback.** The private command reviewed the diff itself when Codex was
>   unavailable. In a transcript that is indistinguishable from an independent review, which defeats
>   the point of the command. Exit 3 (no backend) and exit 4 (backend failed) stop the command.
file: `scripts/review-backend.sh`
>   --backend <name>  Force a backend (overrides REVIEWER). Unavailable → exit 3, never a substitute.

### 4. finding: Running the independent reviewer on the plugin's own port produced twelve findings over three live passes, all confirmed and fixed; a fourth pass found one remaining missing symlink guard.
file: `docs/review-backend.md`
> Twelve findings over three live passes, all confirmed against the code and fixed before the
> commit: commits from another session interleaved inside the review range still contributed hunks;
file: `docs/review-backend.md`
> `--print-prompt` printed nothing in native mode. A fourth pass on the committed result found the
> one place the symlink guard was still missing. The tool caught its own bugs; that is the argument
limits: one codebase, maintainer's own run; no false-positive or missed-bug rate stated.

### 5. technique: Compaction hand-off: a PreCompact hook appends branch, commits, dirty files and active plan to a per-session file; a SessionStart hook matched on "compact" re-injects its last section as additionalContext, capped at 2500 characters.
file: `hooks/compact-handoff-inject.sh`
> # SessionStart hook (matcher "compact"): feed the work state that precompact-handoff.sh wrote right
> # before this compaction back into the fresh context as additionalContext. Without it the handoff
> # file is write-only — the breadcrumb exists, but the compacted session never sees it.
file: `hooks/compact-handoff-inject.sh`
> section = (text[idx:] if idx >= 0 else text).strip()[:2500]

### 6. finding: Hook cost per Bash call: a pure-bash prefilter fast path took 11.2 ms vs 35.6 ms for the full python path (n=100); unconditionally spawning python3 cost ~65 ms per call, which got a secret-scan hook removed.
file: `docs/git-staging-safety.md`
> - **Hooks fire on EVERY Bash call.** A hook that spawns `python3` unconditionally costs ~65 ms per
>   call — the cost that got gitleaks removed (at ~100 Bash calls per session, ~6 s of hook tax).
>   Gate on a pure-bash prefilter first: 8 ms for calls the hook does not care about.
>   Re-measured 2026-08-30 on an arm64 Mac (system python 3.9, n=100 sequential, wall clock incl.
>   spawn): `bash -c true` 6.9 ms · guard fast path 11.2 ms · guard full path 35.6 ms ·
>   `python3 -c pass` alone 19.7 ms. The absolute numbers track the interpreter's start-up time;
file: `hooks/git-staging-guard.sh`
> case "$INPUT" in
>   *git*) ;;                 # might be relevant, fall through
>   *) exit 0 ;;
> esac
limits: one arm64 Mac, system python 3.9, n=100 sequential; absolute numbers track interpreter start-up time.

### 7. idea: An agent's destructive multi-step action fails when the intermediate state is never rendered; force the agent to see the list (stage by name, read the index back) rather than chaining sweep-and-commit.
file: `docs/git-staging-safety.md`
> **Root cause was not missing attribution — it was a missing look.** Staging and committing ran in ONE
> chained call (`git add -A && … && git commit -F -`), so the staged set was never rendered. A week
> earlier in another repo, the same model with the list in front of it correctly excluded four foreign
> files. The discriminator is whether the list was seen.

### 8. technique: PreToolUse habit guard denies bulk `git add -A/./:/` and `git commit -a` (incl. chains and `git -C`) by exiting 2, which blocks the call and returns stderr to the model; exit 1 would not block.
file: `hooks/git-staging-guard.sh`
> # Contract: exit 2 blocks the tool call and shows stderr to Claude as the reason. Exit 1 does NOT
> # block — it is a non-blocking error. The sibling gitleaks hook returned 1 on secrets found and so
> # never blocked anything from the day it was written (fixed to 2, then removed entirely 2026-08-19

### 9. technique: The session-start baseline (HEAD plus already-dirty files) is write-once per session id, so a re-fire after compaction or resume keeps the original scope for later verify and review.
file: `hooks/session-start.sh`
> if [ -s "$COMMIT_FILE" ]; then
>   # Re-fire (compact / resume): keep the recorded baseline, just re-export it for the new process.
