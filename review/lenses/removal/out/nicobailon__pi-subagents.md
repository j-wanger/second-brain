---
repo: nicobailon__pi-subagents
lens: removal
---
## Items

### finding: Dropped guessing from task wording (completionGuard, LLM intent arbiter) whether a delegated task must edit files; tasks failed solely for finishing without edits. Completion now follows the process result and explicit output and acceptance checks (the case to avoid)
file: `CHANGELOG.md`
> - Delegated tasks no longer fail solely because they finish without editing files.
file: `CHANGELOG.md`
> - Stop guessing whether task wording requires file edits. Successful tasks now follow their process result and explicitly configured output and acceptance checks. The `completionGuard` setting and `PI_SUBAGENTS_LLM_INTENT_ARBITER` switch have been removed.
limits: none stated (based on one user's reproduction, #2351)

### instance: Dropped companion-package recommendations surfaced in the session-start transcript and subagent list output, removed one release later because context-visible package recommendations were too noisy (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - Added configurable companion package recommendations for `pi-intercom` and `pi-prompt-template-model`, surfaced in session-start transcript messages, `subagent({ action: "list" })`, and `/subagents-doctor`, with `/subagents-companions` hide/show/status controls. Removed again in the next release after #381 because context-visible package recommendations were too noisy.

### finding: Dropped a verbose subagent tool description and schema (internal maxOutput field, redundant CHAIN DATA FLOW section, long bullets); trimming cut per-turn token cost by ~166 tokens (13%) (the case to avoid)
file: `CHANGELOG.md`
> - Trimmed tool schema and description to reduce per-turn token cost by ~166 tokens (13%). Removed `maxOutput` from the LLM-facing schema (still accepted internally), shortened `context` and `output` descriptions, removed redundant CHAIN DATA FLOW section from tool description, condensed MANAGEMENT bullet points.
limits: none stated (token saving only; no effect on task quality reported)
