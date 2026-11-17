---
repo: openai__codex-plugin-cc
url: https://github.com/openai/codex-plugin-cc
commit: db52e28f4d9ded852ab3942cea316258ae4ef346
studied: 2026-11-16
files_read: [README.md, plugins/codex/CHANGELOG.md, plugins/codex/hooks/hooks.json, plugins/codex/prompts/adversarial-review.md, plugins/codex/prompts/stop-review-gate.md, plugins/codex/scripts/stop-review-gate-hook.mjs, plugins/codex/scripts/lib/git.mjs, plugins/codex/scripts/lib/claude-session-transfer.mjs, plugins/codex/commands/review.md, plugins/codex/commands/transfer.md, plugins/codex/agents/codex-rescue.md, plugins/codex/skills/codex-result-handling/SKILL.md, plugins/codex/skills/gpt-5-4-prompting/SKILL.md, plugins/codex/skills/gpt-5-4-prompting/references/codex-prompt-antipatterns.md, plugins/codex/skills/gpt-5-4-prompting/references/prompt-blocks.md]
---
A Claude Code plugin that calls a second agent (OpenAI Codex) from inside Claude Code for code review, adversarial review, delegated tasks and session hand-off, plus an optional stop-time review gate.

## Items

### 1. technique: Cross-model stop gate: a Stop hook asks a second model to review only the previous turn's edits, parses a first-line ALLOW/BLOCK verdict, and blocks on timeout (15 minutes), empty, unparseable or failed output.
file: `plugins/codex/hooks/hooks.json`
>             "command": "node \"${CLAUDE_PLUGIN_ROOT}/scripts/stop-review-gate-hook.mjs\"",
>             "timeout": 900
file: `plugins/codex/prompts/stop-review-gate.md`
> Your first line must be exactly one of:
> - ALLOW: <short reason>
> - BLOCK: <short reason>
file: `plugins/codex/prompts/stop-review-gate.md`
> Do not treat the previous Claude response as proof that code changes happened; verify that from the repository state before you block.
file: `plugins/codex/scripts/stop-review-gate-hook.mjs`
>   if (result.error?.code === "ETIMEDOUT") {
>     return {
>       ok: false,
>       reason:
>         "The stop-time Codex review task timed out after 15 minutes. Run /codex:review --wait manually or bypass the gate."
>     };
>   }
file: `plugins/codex/scripts/stop-review-gate-hook.mjs`
>   return {
>     ok: false,
>     reason:
>       "The stop-time Codex review task returned an unexpected answer. Run /codex:review --wait manually or bypass the gate."
>   };

### 2. technique: Review context is size-gated: the diff is inlined only when at most 2 files and 256 KB; otherwise the reviewer gets a summary and is told to collect the diff itself; untracked files over 24 KB are skipped with a note.
file: `plugins/codex/scripts/lib/git.mjs`
> const MAX_UNTRACKED_BYTES = 24 * 1024;
> const DEFAULT_INLINE_DIFF_MAX_FILES = 2;
> const DEFAULT_INLINE_DIFF_MAX_BYTES = 256 * 1024;
file: `plugins/codex/scripts/lib/git.mjs`
>   return "The repository context below is a lightweight summary. Inspect the target diff yourself with read-only git commands before finalizing findings.";
file: `plugins/codex/scripts/lib/git.mjs`
>     return `### ${relativePath}\n(skipped: ${stat.size} bytes exceeds ${MAX_UNTRACKED_BYTES} byte limit)`;

### 3. technique: Adversarial review prompt sets a skeptical stance, a material-findings bar, per-finding confidence 0 to 1, explicit inference labeling, and prefers one strong finding over several weak ones.
file: `plugins/codex/prompts/adversarial-review.md`
> Your job is to break confidence in the change, not to validate it.
file: `plugins/codex/prompts/adversarial-review.md`
> - a confidence score from 0 to 1
file: `plugins/codex/prompts/adversarial-review.md`
> If a conclusion depends on an inference, state that explicitly in the finding body and keep the confidence honest.
> </grounding_rules>
> 
> <calibration_rules>
> Prefer one strong finding over several weak ones.
> Do not dilute serious issues with filler.
> If the change looks safe, say so directly and return no findings.

### 4. idea: Tighten the prompt contract (task, output shape, follow-through default, verification and grounding blocks) before raising reasoning effort; one task per run.
file: `plugins/codex/skills/gpt-5-4-prompting/SKILL.md`
> - Prefer one clear task per Codex run. Split unrelated asks into separate runs.
> - Tell Codex what done looks like. Do not assume it will infer the desired end state.
> - Add explicit grounding and verification rules for any task where unsupported guesses would hurt quality.
> - Prefer better prompt contracts over raising reasoning or adding long natural-language explanations.
file: `plugins/codex/skills/gpt-5-4-prompting/SKILL.md`
> - Do not raise reasoning or complexity first. Tighten the prompt and verification rules before escalating.

### 5. instance: Delegation subagent is a thin forwarder that must not do the work itself, returns the delegate's output verbatim, and returns nothing on failure rather than a substitute answer. (unmeasured)
file: `plugins/codex/agents/codex-rescue.md`
> You are a thin forwarding wrapper around the Codex companion task runtime.
file: `plugins/codex/agents/codex-rescue.md`
> - Return the stdout of the `codex-companion` command exactly as-is.
> - If the Bash call fails or Codex cannot be invoked, return nothing.
file: `plugins/codex/skills/codex-result-handling/SKILL.md`
> - For `codex:codex-rescue`, if Codex was never successfully invoked, do not generate a substitute answer at all.

### 6. instance: Review output is advisory: after presenting another agent's findings the host agent must stop and ask which to fix, never auto-apply, and must preserve the reviewer's inference/uncertainty labels. (unmeasured)
file: `plugins/codex/skills/codex-result-handling/SKILL.md`
> - Preserve evidence boundaries. If Codex marked something as an inference, uncertainty, or follow-up question, keep that distinction.
file: `plugins/codex/skills/codex-result-handling/SKILL.md`
> - CRITICAL: After presenting review findings, STOP. Do not make any code changes. Do not fix any issues. You MUST explicitly ask the user which issues, if any, they want fixed before touching a single file. Auto-applying fixes from a review is strictly forbidden, even if the fix is obvious.

### 7. technique: Session transfer between agents imports the host's JSONL transcript into a resumable thread, restricted by realpath to the host's projects directory.
file: `plugins/codex/scripts/lib/claude-session-transfer.mjs`
>   const relative = path.relative(projects, source);
>   if (relative === "" || relative === ".." || relative.startsWith(`..${path.sep}`) || path.isAbsolute(relative)) {
>     throw new Error(`Codex can import Claude sessions only from ${CLAUDE_PROJECTS_DIR}: ${source}`);
>   }
