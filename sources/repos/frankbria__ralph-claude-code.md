---
repo: frankbria__ralph-claude-code
url: https://github.com/frankbria/ralph-claude-code
commit: 11f9df5becc8093ff2265542107e8e53a42e9970
studied: 2026-11-16
files_read: [README.md, templates/PROMPT.md, lib/circuit_breaker.sh, lib/file_protection.sh, lib/response_analyzer.sh, ralph_loop.sh, docs/adr/0002-agent-adapter-contract.md]
---
Ralph is a bash harness that runs Claude Code headlessly in a loop (the "Ralph Wiggum" technique) against a task list until done, with exit detection, a stagnation circuit breaker, rate limits and optional sandboxing.

## Items

### 1. technique: Dual-condition exit gate: the loop exits as complete only when at least 2 completion indicators coincide with the agent's explicit EXIT_SIGNAL=true; a safety breaker forces exit after 5 consecutive EXIT_SIGNAL=true responses.
file: `ralph_loop.sh`
>     if [[ $recent_completion_indicators -ge 2 ]] && [[ "$claude_exit_signal" == "true" ]]; then
file: `ralph_loop.sh`
>     # 3. Safety circuit breaker - force exit after 5 consecutive EXIT_SIGNAL=true responses
>     # Note: completion_indicators only accumulates when Claude explicitly sets EXIT_SIGNAL=true

### 2. technique: Stagnation circuit breaker (CLOSED/HALF_OPEN/OPEN): opens after 3 loops without progress, 5 loops with the same error, or 2 loops with permission denials; goes HALF_OPEN after 2 no-progress loops; retries after a 30-minute cooldown.
file: `lib/circuit_breaker.sh`
> CB_NO_PROGRESS_THRESHOLD=${CB_NO_PROGRESS_THRESHOLD:-3}        # Open circuit after N loops with no progress
> CB_SAME_ERROR_THRESHOLD=${CB_SAME_ERROR_THRESHOLD:-5}          # Open circuit after N loops with same error
> CB_OUTPUT_DECLINE_THRESHOLD=${CB_OUTPUT_DECLINE_THRESHOLD:-70} # Open circuit if output declines by >70%
> CB_PERMISSION_DENIAL_THRESHOLD=${CB_PERMISSION_DENIAL_THRESHOLD:-2}  # Open circuit after N loops with permission denials (Issue #101)
> CB_COOLDOWN_MINUTES=${CB_COOLDOWN_MINUTES:-30}                      # Minutes before OPEN → HALF_OPEN auto-recovery (Issue #160)
file: `lib/circuit_breaker.sh`
>             elif [[ $consecutive_no_progress -ge 2 ]]; then
>                 new_state="$CB_STATE_HALF_OPEN"

### 3. technique: Progress is judged first from git (uncommitted changes), then from the agent's self-reported status; a loop where the agent asked questions is neither progress nor stagnation and does not advance the no-progress counter.
file: `lib/circuit_breaker.sh`
>     # Detect progress from multiple sources:
>     # 1. Files changed (git diff)
>     # 2. Completion signal in response analysis (STATUS: COMPLETE or has_completion_signal)
>     # 3. Claude explicitly reported files modified in RALPH_STATUS block
file: `lib/circuit_breaker.sh`
>     elif [[ "$asking_questions" == "true" ]]; then
>         # Claude is asking questions — not progress, but not stagnation either.
>         # Suppress no-progress counter; corrective context will redirect next loop.

### 4. technique: Each loop gets a short injected context (capped at ~500 chars): loop number, remaining task count, non-closed breaker state, the previous loop's summary cut to 200 chars, and a corrective note if the agent asked questions last loop.
file: `ralph_loop.sh`
>         local prev_summary=$(jq -r '.analysis.work_summary // ""' "$RESPONSE_ANALYSIS_FILE" 2>/dev/null | head -c 200)
file: `ralph_loop.sh`
>             context+="IMPORTANT: You asked questions in the previous loop. This is a headless automation loop with no human to answer. Do NOT ask questions. Choose the most conservative/safe default and proceed autonomously. "
file: `ralph_loop.sh`
>     # Limit total length to ~500 chars
>     echo "${context:0:500}"

### 5. technique: Question detection in headless runs is a fixed list of phrase patterns matched against the agent's output.
file: `lib/response_analyzer.sh`
> QUESTION_PATTERNS=("should I" "would you" "do you want" "which approach" "which option" "how should" "what should" "shall I" "do you prefer" "can you clarify" "could you" "what do you think" "please confirm" "need clarification" "awaiting.*input" "waiting.*response" "your preference")

### 6. instance: The agent must end every loop with a machine-parseable status block that the harness reads for exit and progress decisions (unmeasured)
file: `templates/PROMPT.md`
> **IMPORTANT**: At the end of your response, ALWAYS include this status block:
file: `templates/PROMPT.md`
> EXIT_SIGNAL: false | true

### 7. instance: Prompt constrains each autonomous loop to one task and caps testing at about 20% of effort to avoid test-only busy work (unmeasured)
file: `templates/PROMPT.md`
> - ONE task per loop - focus on the most important thing
file: `templates/PROMPT.md`
> - LIMIT testing to ~20% of your total effort per loop
