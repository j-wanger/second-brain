---
repo: nirecom__agents
url: https://github.com/nirecom/agents
commit: 49d055a8c2e060b47d8cc5fe99c11ea40830b8db
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, settings.json, docs/architecture/concern-ledger.md, docs/architecture/rtk.md, docs/history.md, docs/history/2026.md, agents/outline-planner.md, bin/lib/concern-ledger/core.sh, bin/lib/concern-ledger/reduce.sh, hooks/workflow-gate.js, hooks/stop-premature-stop-guard.js, hooks/scan-inbound.js, hooks/block-subagent-sentinels.js, hooks/lib/decision-time-limit.js, hooks/workflow-gate/review-scope-delta.js]
---
A Claude Code (and Copilot) harness that encodes a development workflow (research, plan, tests, code, security review, docs, merge) as a hook-enforced per-session state machine, with Claude/Codex plan-review loops and a persistent concern ledger for multi-round reviews.

## Items

### 1. technique: Encode the agent's process as a state machine the model queries for its next step; a PreToolUse hook blocks `git commit` until every required step is complete or explicitly skipped with a reason.
file: `README.md`
> Most agent frameworks rely on the model to remember process steps. This framework encodes
> the dev workflow as a deterministic next-step-driven state machine. After each skill completes,
> the model queries `bin/workflow/next-step` for the next step; a PreToolUse hook physically
> blocks `git commit` until every required step completes or is explicitly skipped with a reason.
file: `hooks/workflow-gate.js`
> // Claude Code PreToolUse hook: enforce workflow step completion before git commit

### 2. technique: A Stop hook detects when the agent stops while the state machine still says ACTION=invoke, blocks the stop to auto-resume it, and keeps an exemption table for legitimate pauses (user dialog, awaiting approval, step in flight).
file: `hooks/stop-premature-stop-guard.js`
> // Stop hook: C4 premature-stop guard — detects ACTION=invoke being ignored and auto-resumes Claude.
> // Fires when Claude stops despite next-step returning ACTION=invoke (workflow step pending).
> // Records a warning/workflow finding and outputs decision:block to trigger auto-resume.
file: `hooks/stop-premature-stop-guard.js`
> { id: "step-in-flight",    phase: "session", test: (c, d) => !!d.anyStepInFlight(c.sid) },

### 3. technique: Step-completion markers are echo sentinels; the model may emit ordinary step marks, but the user-verification sentinel is an `ask` permission, and a hook blocks subagents from emitting any sentinel or advancing state.
file: `settings.json`
> "ask": [
>       "Bash(echo \"<<WORKFLOW_USER_VERIFIED: *>>\")",
file: `README.md`
> `ask` permission dialog is intentional: it ensures the model cannot mark a step done
> or override a gate without explicit user confirmation.
file: `hooks/block-subagent-sentinels.js`
> const BLOCK_MESSAGE =
>   "subagent cannot emit WORKFLOW sentinels — sentinels are reserved for the orchestrator (main conversation)";

### 4. idea: When tracking review findings across rounds, prefer identity rules whose failure is visible: a wrong merge of two concerns is silent and permanent, a missed merge is visible and cheap, so bind only on declared identity, never on similarity.
file: `docs/architecture/concern-ledger.md`
> The rejected alternatives were all forms of inference: same position in the list, same count of findings, similar wording above some threshold. Each fails in the same direction. A wrong bind is silent and permanent: it stamps one concern's history, severity, and round span onto different text, and no later round can detect that it happened. A missed bind is visible and cheap — the author sees one concern twice and says so.

### 5. technique: Concern ledger gives each reviewer finding a stable ID across rounds; a finding binds to an existing ID only if the reviewer names it or its frozen discriminator (8 hex of a hash over case-folded, token-sorted text) matches exactly.
file: `docs/architecture/concern-ledger.md`
> The ledger binds a report to an existing ID on exactly two grounds: the producer named the ID, or the concern's frozen discriminator — a hash of its case-folded, token-sorted text — matches exactly. Nothing else binds.
file: `bin/lib/concern-ledger/core.sh`
> # cl_discrim <text> — 8 hex over the case-folded, token-sorted text. Frozen at
> # first observation, so a reworded restatement deliberately does NOT match.

### 6. technique: A concern the reviewer stopped mentioning is marked resolved only if every producer's round was COMPLETE (min of self-reported execution and parser readability); otherwise it stays open and flagged stale, because absence may mean "not examined".
file: `docs/architecture/concern-ledger.md`
> So every staged round carries a three-valued completeness label (`COMPLETE` / `PARTIAL` / `ABSENT`), computed as the weaker of two independent signals: how the producer described its own execution, and how much of its report the parser could read. A producer that claims a clean sweep but emits an unreadable report is not complete.
file: `bin/lib/concern-ledger/reduce.sh`
> if [ "$blocked" -eq 1 ]; then flags="$(_cl_flag_add "$flags" "stale")"; fi
>         if [ "$amb" -eq 1 ]; then flags="$(_cl_flag_add "$flags" "ambiguous")"; blocked=1; fi
>         [ "$blocked" -eq 0 ] && CL_E_STATE[$id]="resolved"

### 7. finding: Under concurrent tool calls Claude Code cancelled slow PreToolUse hooks, silently dropping denies; worst ordinary decision was about 2.0 s but rose to about 8.7 s with 7 parallel sessions, so allow-deny hooks now ask after 10 s instead of being cancelled at 15 s.
file: `hooks/lib/decision-time-limit.js`
> // Below the 15 s settings.json timeout, above the worst measured ordinary decision.
> // Under load from 7 parallel sessions that rose to about 8.7 s (block-case-markers) and 8.0 s
> // (enforce-worktree), wall-clock durationMs from Claude Code transcripts, node start included.
> // 10 s leaves 5 s before the kill for node start, output and exit. That margin is estimated
file: `docs/history.md`
> Background: under concurrent tool calls Claude Code cancelled slow hooks at their `timeout`, so a deny silently vanished and an allow turned into a permission dialog.
file: `docs/history.md`
> first set to 8 s from the worst measured ordinary decision, about 2.0 s, times a safety factor of 4, then raised to 10 s after 8.7 s was observed across parallel sessions
limits: margin before kill is "estimated"; a check that can never fit (e.g. a 750-file commit scan) asks after 10 s; "The original dialog could not be reproduced on the final code"; single maintainer's machines.

### 8. technique: PostToolUse hook scans WebFetch results for prompt-injection signals with regexes, blocking high-confidence patterns (ChatML tags, "ignore previous instructions") and warning on role tags and long base64 blobs; fails open on parse errors.
file: `hooks/scan-inbound.js`
> // Claude Code PostToolUse hook: scan WebFetch results for prompt injection signals.
> //
> // BLOCK (high-confidence): chatml_tag, direct_override, direct_override_jp,
> //   disregard_jp, expose_system_jp, content_too_large
> // WARN (low-confidence): role_tag, base64_blob (60+ chars, benign-context excluded)
> // Fail-open on parse errors.

### 9. technique: Bash output is compressed by an external tool (RTK) via a PreToolUse rewrite to cut input tokens, but the harness's own workflow plumbing is always exempt so control signals reach the model at full fidelity.
file: `docs/architecture/rtk.md`
> Agents repo internal commands are always excluded: any command headed by a
> `bin/` script or referencing `$AGENTS_MAIN_ROOT` bypasses RTK wrapping
> unconditionally (`isAgentsEmit` guard). This ensures workflow-critical plumbing
> runs at full fidelity regardless of RTK being on or off.

### 10. technique: Re-review after a code change sends the reviewer only the changed tests plus tests covering changed files, falling back to a full review when no manifest exists or the delta exceeds 50% of staged tests.
file: `docs/history.md`
> it falls back to a full review when no manifest exists, an implementation change has no covering test, the header map is unavailable, or the delta exceeds 50% of the staged tests.
file: `hooks/workflow-gate/review-scope-delta.js`
> const LARGE_CHANGE_REVIEW_RATIO = 0.5;

### 11. instance: Cross-provider adversarial planning: Claude drafts and Codex reviews turn by turn until both agree, with Claude's own reviewer subagent as visible fallback when Codex is unavailable. (unmeasured)
file: `README.md`
> **Two AI providers, one planning loop** — Claude drafts and Codex (OpenAI) reviews adversarially, turn by turn, until both agree. The blind spots one model carries, the other catches.

### 12. instance: Outline planning is forced to stay at direction level (2-3 mutually exclusive approaches, no file paths or step sequences) before a detailed plan is written. (unmeasured)
file: `README.md`
> `/make-outline-plan` runs outline-planner + outline-reviewer subagents to surface
> 2–3 mutually-exclusive high-level directions (file paths and step sequences explicitly
> forbidden — direction only)
