---
repo: hamelsmu__claude-review-loop
url: https://github.com/hamelsmu/claude-review-loop
commit: 244f4c7bc15e98552af7cc5a67e70dfcdea9ab12
studied: 2026-11-16
files_read: [README.md, plugins/review-loop/AGENTS.md, plugins/review-loop/hooks/stop-hook.sh, plugins/review-loop/hooks/hooks.json, plugins/review-loop/scripts/setup-review-loop.sh, plugins/review-loop/commands/review-loop.md, plugins/review-loop/commands/cancel-review.md]
---
A Claude Code plugin that uses a Stop hook to turn every task into a two-phase loop: the agent implements, then is blocked from exiting until a different model (Codex) reviews the changes and the agent addresses the review.

## Items

### 1. technique: A Stop hook runs a file-backed two-phase state machine (task, addressing); it blocks exit after the task phase and only allows exit once the review file exists on disk.
file: `plugins/review-loop/hooks/stop-hook.sh`
> #   Phase 1 (task):       Claude finishes work → hook prepares Codex runner script → blocks exit
> #   Phase 2 (addressing): Claude runs Codex, addresses review → hook verifies review exists → allows exit
file: `plugins/review-loop/hooks/stop-hook.sh`
> REVIEW_FILE="reviews/review-${REVIEW_ID}.md"
>     if [ -f "$REVIEW_FILE" ]; then
file: `plugins/review-loop/AGENTS.md`
> - The `addressing` phase verifies the review file exists before allowing exit — Claude cannot skip the review

### 2. technique: Cross-model review: Codex orchestrates parallel review sub-agents (diff, holistic, plus Next.js and UX only when file detection matches), each returns text, then one consolidator deduplicates into a single severity-ordered file.
file: `plugins/review-loop/hooks/stop-hook.sh`
> Use multi-agent to run the following review agents IN PARALLEL. Each agent should return its findings as structured text (not write to files). After ALL agents complete, consolidate their findings into a single deduplicated review file.
file: `plugins/review-loop/hooks/stop-hook.sh`
> 2. Deduplicate: if multiple agents flagged the same issue, keep the most detailed version
> 3. Organize all findings by severity (critical first, then high, medium, low)
file: `README.md`
> The plugin spawns up to 4 parallel Codex sub-agents, depending on project type:

### 3. technique: The implementing agent is told to judge each review finding independently, fix only what it agrees with, note why it skips the rest, and work critical/high first.
file: `plugins/review-loop/hooks/stop-hook.sh`
> 2. For each item, independently decide if you agree
> 3. For items you AGREE with: implement the fix
> 4. For items you DISAGREE with: briefly note why you are skipping them
> 5. Focus on critical and high severity items first
file: `plugins/review-loop/hooks/stop-hook.sh`
> Use your own judgment. Do not blindly accept every suggestion."

### 4. technique: Fail-open loop control: any hook error approves exit via an ERR trap, and a missing review gets one re-prompt (retry count reaching 2 approves exit) so the agent is never trapped in a broken loop.
file: `plugins/review-loop/hooks/stop-hook.sh`
> # On any error, default to allowing exit (never trap the user in a broken loop).
file: `plugins/review-loop/hooks/stop-hook.sh`
> if [ "$RETRY_COUNT" -ge 2 ]; then
>         # Already told Claude to run the script once — Codex failed, don't retry
file: `plugins/review-loop/AGENTS.md`
> - All `jq` calls that produce block decisions MUST have a `|| printf '...'` fallback — if jq fails, the ERR trap would silently approve exit and drop the review

### 5. technique: The slow reviewer is not run inside the hook (30s timeout); the hook writes a prompt file and runner script and the block reason tells the agent to run it via Bash with a 600000ms timeout, so output streams to the user.
file: `plugins/review-loop/hooks/stop-hook.sh`
> # Instead of running Codex inside this hook (which blocks Claude and
>     # hides all output), we write the prompt and a runner script, then tell
>     # Claude to execute it via Bash so Codex output streams to the user.
file: `plugins/review-loop/hooks/stop-hook.sh`
> Execute this command (use a 600000ms timeout since reviews can take several minutes):
file: `plugins/review-loop/hooks/hooks.json`
> "timeout": 30,

### 6. instance: The reviewer agent runs by default with approvals and sandbox bypassed; the sandboxed mode is opt-in. The setup script also claims a self-review fallback that the hook does not implement (it blocks with install instructions). (unmeasured)
file: `README.md`
> | `REVIEW_LOOP_CODEX_FLAGS` | `--dangerously-bypass-approvals-and-sandbox` | Flags passed to `codex`. Set to `--sandbox workspace-write` for safer sandboxed reviews. |
file: `plugins/review-loop/scripts/setup-review-loop.sh`
> echo "Warning: 'codex' CLI not found. The review phase will fall back to self-review."
file: `plugins/review-loop/hooks/stop-hook.sh`
> REASON="ERROR: Codex CLI is not installed. The review loop requires Codex for independent code review.

### 7. instance: The holistic reviewer grades "agent readiness": per-directory AGENTS.md with CLAUDE.md symlinks, telemetry, types and guardrails so agents working on the code succeed. (unmeasured)
file: `plugins/review-loop/hooks/stop-hook.sh`
> - Does every major directory have an AGENTS.md with operating guidelines for agents?
> - Is there a CLAUDE.md symlinked to each AGENTS.md for Claude Code compatibility?
file: `plugins/review-loop/hooks/stop-hook.sh`
> - Are there proper constraints and guardrails so agents working on the code are set up for success?
