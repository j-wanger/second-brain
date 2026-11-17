---
name: Finish the unblocked work before asking
aliases: [do not stop early, ask at the end, act on the likeliest reading]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: ask-before-acting-when-ambiguous, type: overlaps, why: "shared: when an agent should ask about an unclear task; differs: that one asks one targeted question before acting, this one acts on the likeliest reading and asks first only when none is likeliest"}
  - {to: serve-a-working-default, type: supports, why: "both have the actor proceed on the favoured reading and state it, rather than stall on the doubt"}
---
Ending a turn stops all work until the user returns. So act on the likeliest reading, finish every part not blocked, and ask first only when no reading is likeliest or only the user has what the task needs.

## Implementations
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a coding agent's prompt says to name the reading taken in the final message, finish everything not depending on the stuck part, open with what is stuck, and try a step before reporting it will fail (unmeasured)
- sources/repos/aaif-goose__goose.md: goal mode injects a hidden message when the agent tries to end its turn, asking once whether the stated goal is fully met; grind mode tells it to keep working until max turns (unmeasured)

## History
- 2026-11-17 b102: created from the Claude Code system-prompts archive; overlaps ask-before-acting-when-ambiguous
- 2026-11-17 b109: refined with the goose repo study; statement unchanged
