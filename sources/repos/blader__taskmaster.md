---
repo: blader__taskmaster
url: https://github.com/blader/taskmaster
commit: a1f3feb427fa1d167640c9c1b94013492ad1d15d
studied: 2026-11-16
files_read: [README.md, SKILL.md, docs/SPEC.md, taskmaster-compliance-prompt.sh, hooks/check-completion.sh, check-completion.sh, hooks/inject-continue-codex.sh]
---
A completion guard for coding agents (Claude Code and Codex): it refuses to let the agent stop until the agent emits an explicit, session-scoped done token, and re-prompts it with a goal-checking prompt otherwise.

## Items

### 1. idea: Progress is not completion; an agent's stop should require explicit machine-checkable evidence, not a convincing summary
file: `README.md`
> Taskmaster is built around one idea: progress is not completion.
>
> - Evidence over narrative:
>   The agent should not be allowed to stop based on a convincing summary alone.
>   Completion must be explicit and machine-checkable.

### 2. technique: A Stop hook blocks stopping unless the last assistant message (or transcript tail) contains TASKMASTER_DONE::<session_id>, returning the compliance prompt as the block reason
file: `hooks/check-completion.sh`
> # Primary: check last_assistant_message (most reliable — no transcript parsing needed)
> LAST_MSG=$(echo "$INPUT" | jq -r '.last_assistant_message // ""')
> if [ -n "$LAST_MSG" ] && echo "$LAST_MSG" | grep -Fq "$DONE_SIGNAL" 2>/dev/null; then
>   HAS_DONE_SIGNAL=true
> fi
file: `hooks/check-completion.sh`
> jq -n --arg reason "$REASON" '{ decision: "block", reason: $reason }'

### 3. technique: The completion hook skips subagents by treating transcripts under 20 lines as subagent runs, and caps blocks with TASKMASTER_MAX (default 0 = unlimited)
file: `hooks/check-completion.sh`
> # --- skip subagents: they have very short transcripts ---
> if [ -f "$TRANSCRIPT" ]; then
>   LINE_COUNT=$(wc -l < "$TRANSCRIPT" 2>/dev/null || echo "0")
>   if [ "$LINE_COUNT" -lt 20 ]; then
>     exit 0
>   fi
> fi
file: `hooks/check-completion.sh`
> # Optional escape hatch. Default is infinite (0) so hook keeps firing.
> if [ "$MAX" -gt 0 ] && [ "$NEXT" -ge "$MAX" ]; then

### 4. technique: The re-prompt changes its preamble when the last 40 transcript lines contain a tool error, telling the agent to resolve errors before declaring done
file: `hooks/check-completion.sh`
>   if tail -40 "$TRANSCRIPT" 2>/dev/null | grep -qi '"is_error":\s*true'; then
>     HAS_RECENT_ERRORS=true
>   fi
file: `hooks/check-completion.sh`
>   PREAMBLE="Recent tool errors were detected. Resolve them before declaring done."

### 5. technique: The continuation prompt forces a binary yes/no on whether the user's verbatim goal is met, names common stop rationalizations as invalid, and requires actually running planned verification steps
file: `taskmaster-compliance-prompt.sh`
>    a. What is the user's stated goal or success criterion? Write it out verbatim.
>    b. Is it achieved RIGHT NOW? Answer "yes" or "no". Not "partially", not "mostly", not "significant progress was made". Yes or no.
file: `taskmaster-compliance-prompt.sh`
>    "Diminishing returns", "distributed profile", "no single dominant hotspot", "would require broader architectural changes", or any variation of "I made good progress" are NOT valid reasons to stop. These are rationalizations. The user asked for the goal, not for progress toward it.
file: `taskmaster-compliance-prompt.sh`
> If the plan includes ANY verification steps (builds, tests, lints, type-checks, manual validation, smoke tests, functional tests, or any other form of verification), you MUST actually execute them and see them pass — do not skip them or just claim they pass.

### 6. technique: Where the agent host exposes no stop hook (Codex TUI), a wrapper tails the session log for task_complete events and injects the continuation prompt into the same running process via an expect PTY
file: `SKILL.md`
> Taskmaster for Codex uses session-log polling plus automatic continuation.
> Codex TUI does not currently expose arbitrary writable stop hooks, so this
> skill implements the same completion contract externally.
file: `docs/SPEC.md`
> - Polls queue files.
> - Injects payload into the same Codex PTY via bracketed paste.
> - Submits prompt with Enter after fixed short delay.

### 7. instance: Recovery from an incomplete turn continues in the same running session rather than restarting, and user stop/skip instructions override the completion push (unmeasured)
file: `README.md`
> - Same-session recovery:
>   When a turn is incomplete, the right move is to continue in the same running
>   session, not restart from scratch.
file: `taskmaster-compliance-prompt.sh`
> IMPORTANT: The user's latest instructions always take priority. If the user said to stop, move on, or skip something, respect that — do not force completion of work the user no longer wants.
