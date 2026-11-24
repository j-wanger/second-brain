---
name: Finish the unblocked work before asking
aliases: [do not stop early, ask at the end, act on the likeliest reading]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: ask-before-acting-when-ambiguous, type: overlaps, why: "shared: when an agent should ask about an unclear task; differs: that one asks one targeted question before acting, this one acts on the likeliest reading and asks first only when none is likeliest"}
  - {to: serve-a-working-default, type: supports, why: "both have the actor proceed on the favoured reading and state it, rather than stall on the doubt"}
---
Ending a turn stops all work until the user returns. So act on the likeliest reading, finish every part not blocked, and ask first only when no reading is likeliest or only the user has what the task needs.

## Implementations
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a coding agent's prompt says to name the reading taken in the final message, finish everything not depending on the stuck part, open with what is stuck, and try a step before reporting it will fail (unmeasured)
- sources/repos/clirimajeti__eslint-pattern-rules.md: in automatic mode the skill asks only at doc edits, doc-code contradictions and high-risk candidates; with nobody to answer it takes the safer side, suggest over fix and the narrower scope (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: the blocking ask tool is reserved for picking among concrete options with no reasonable default; for yes/no confirmations where no is the safe default the agent proceeds and the user can interrupt (unmeasured)
- sources/repos/nirecom__agents.md: the agent tries the tool path before asking, escalates only when it is blocked, never repeats an ask, and bundles 2 or more dependent non-destructive steps into one script (unmeasured)
- sources/repos/nirecom__agents.md: a rubric of five structural signals proceeds silently at 0-1 and only proposes a task split at 2 or more, never applying it without the user; ambiguity proceeds at the smaller scope (unmeasured)
- sources/repos/winnin__farol.md: an unsupervised spec says to take the most conservative option on ambiguity, log it and move on without asking; after three failed attempts, log and fall back (unmeasured)

## History
- 2026-11-17 b102: created from the Claude Code system-prompts archive; overlaps ask-before-acting-when-ambiguous
- 2026-11-17 b109: refined with the goose repo study; statement unchanged
- 2026-11-17 f-b109: goose goal-mode line removed (verifier b109, log 15575): goal and grind modes involve no question to the user; moved to enforce-advice-at-action-points; statement unchanged
- 2026-11-17 b119: refined with the eslint-pattern-rules repo study; statement unchanged
- 2026-11-18 b143: refined with the nanoclaw repo study; statement unchanged
- 2026-11-18 b144: refined with the nirecom/agents repo; statement unchanged
- 2026-11-18 b144: refined with the nirecom/agents repo; statement unchanged
- 2026-11-18 b163: refined with a second farol repo study; statement unchanged
- 2026-11-23 b180: install-question-banner-missed-setup-target (evidence+) attached from gbrain (removal lens); statement unchanged
