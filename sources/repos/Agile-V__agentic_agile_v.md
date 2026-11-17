---
repo: Agile-V__agentic_agile_v
url: https://github.com/Agile-V/agentic_agile_v
commit: 54eaa5451fcbfe9fa1c59355584deddbf7cef342
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/agentic-agile-v.md, docs/control-matrix.md, PCB_REALITY_CHECK.md, .openhands/hooks.json, .openhands/hooks/enforce_control_matrix.sh, .openhands/hooks/block_unsafe_commands.sh, .openhands/hooks/enforce_task_brief.sh, .openhands/hooks/validate_scope.sh, .openhands/hooks/validate_evidence_on_stop.sh, .openhands/hooks/generate_handoff_on_session_end.sh, src/agilev/openhands/control_hooks.py, src/agilev/wiki/freshness.py]
---
A process scaffold and Python/CLI runtime that wraps coding agents (OpenHands as the execution backend) in a brief-first, risk-tiered, evidence-gated engineering workflow enforced through lifecycle hooks.

## Items

### 1. technique: Conversation-to-contract gate: a user_prompt_submit hook denies the prompt unless a task ID resolves (env, branch name, or prompt) and a task brief file exists for it
file: `docs/agentic-agile-v.md`
> Conversation is useful for discovery. It should not be the implementation artifact.
file: `.openhands/hooks/enforce_task_brief.sh`
> BRIEF_PATH=".agentic-agile-v/tasks/$TASK_ID/task_brief.md"
> if [ ! -f "$BRIEF_PATH" ]; then
>     cat <<EOF
> {
>   "decision": "deny",

### 2. technique: Completion gate: a stop hook blocks the agent from finishing until the task's evidence bundle validates, with required evidence scaled by risk tier up to L4; it allows completion if the CLI is absent
file: `README.md`
> | L4 | Safety, hardware/firmware, regulated, money movement, critical infrastructure | Independent verification, HIL/simulation/formal evidence, traceability matrix, approval |
file: `.openhands/hooks/validate_evidence_on_stop.sh`
> # Block completion until evidence passes validation
file: `.openhands/hooks/validate_evidence_on_stop.sh`
>     # agilev not available, allow with warning
file: `AGENTS.md`
> A change is not complete because code was generated. It is complete only when the evidence bundle satisfies the required risk level.

### 3. technique: Pre-tool scope check: every file-touching tool call is matched against the allowed paths parsed from the task brief, denying out-of-scope edits
file: `.openhands/hooks/validate_scope.sh`
> validator = ScopeValidator()
> policy = validator.parse_task_brief_scope('$TASK_ID')
> 
> allowed, reason = policy.is_path_allowed('$FILE_PATH')

### 4. technique: Regex denylist of destructive shell commands (rm -rf /, dd, mkfs, fork bomb, curl-pipe-sudo) applied in a pre_tool_use hook on the terminal tool
file: `.openhands/hooks/block_unsafe_commands.sh`
> DANGEROUS_PATTERNS=(
>     "rm -rf /"
>     "dd if="
>     "mkfs"
>     ":(){ :|:& };:"
>     "chmod 777"
>     "> /dev/sd"
>     "curl .* | sudo bash"
>     "wget .* | sudo sh"
> )

### 5. technique: Machine-readable control matrix (data class, tools, model/vendor, cost limit, human gates, rollback, owners) checked per tool call; fail-open by default, fail-closed only with strict mode 1
file: `docs/control-matrix.md`
> The control matrix is the operating control record for all agentic task execution. It provides machine-readable policy for data class, tool use, model/vendor, log routing, max permissions, Human Gates, test requirements, cost limits, rollback plans, and owner accountability.
file: `.openhands/hooks/enforce_control_matrix.sh`
> # Set AGILEV_STRICT_MODE=1 to block all tool calls when the CLI is unavailable.
> # Default: fail-open (warn only) so that repos without agilev installed are not blocked.

### 6. instance: Staged rollout of agent guardrails from syntax-only validation to warnings to fail-closed by risk tier, then globally (unmeasured)
file: `docs/control-matrix.md`
> | 2 | Enable warnings. Hooks log decisions. Deny decisions warn for low-risk. | Set `AGILEV_STRICT_MODE=0`, deploy hooks, verify log output for a few tasks. |
> | 3 | Fail closed for L3+. Gated/forbidden actions block high-risk tasks. | Set `minimum_risk_level: L3` controls to active; verify L3 tasks are blocked on policy violations. |

### 7. technique: Audit log of guardrail decisions as append-only JSONL; log write failures go to stderr and never block enforcement
file: `src/agilev/openhands/control_hooks.py`
>     Write failures are logged to stderr but never propagated — logging must
>     not block enforcement.

### 8. technique: Session-end hook writes a handoff file listing changed files and next steps for the next session or reviewer
file: `.openhands/hooks/generate_handoff_on_session_end.sh`
> HANDOFF_PATH="$TASK_DIR/openhands_handoff.md"
> 
> # Get changed files
> CHANGED_FILES=$(git diff --name-only 2>/dev/null | head -20 || echo "Unable to determine")

### 9. technique: Staleness check for generated docs used as agent context: a wiki page is stale if any declared source path changed after the manifest's generated_at, or no longer exists
file: `src/agilev/wiki/freshness.py`
>     A page is considered stale if any of its declared source paths (files or
>     directories) have a modification time newer than the manifest's
>     `generated_at` timestamp, or if a declared source path no longer exists.

### 10. instance: Hard human-approval red line before any AI-generated hardware design leaves the building (unmeasured)
file: `AGENTS.md`
> - **PCB/Hardware Manufacturing Red Line:** No AI-generated PCB design may be sent to fabrication, customers, test subjects, or production without explicit human electrical engineering approval and risk-appropriate evidence. This is a BLOCKING GATE.
