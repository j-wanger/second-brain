---
name: Reset the context, not compact it, when a run fixates
aliases: [context inertia, reset with a note]
kind: pattern
parent: persist-state-before-context-loss
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: learn-the-context-policy, type: contrasts, why: "compaction, a fixed policy, keeps the fixation; here the fix is a deliberate full reset rather than a better choice of what to keep"}
---
Applied to a run fixated on a hypothesis or subtask past its use: clear the context and restart from a short note, keeping the environment. Compaction does not cure this; it keeps the in-progress work driving the fixation.

## Implementations
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: context inertia named as a failure of long runs; his companion post says compaction preserves the in-progress work that drives the fixation (unmeasured)
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: watch context near 200K tokens and reset when the agent flails, a rule of thumb (unmeasured)
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: after two failed corrections, clear and write one better prompt; a third correction adds failed attempts to re-read (unmeasured)
- sources/repos/DeepCommit-ai__SWE-Milestone.md: after nine no-progress attempts on one resumed session the harness starts a fresh session in the same container; one session had grown past the model's window (unmeasured)
- sources/repos/trailofbits__claude-code-config.md: README: after two failed corrections on one issue, restart, since the context is polluted with failed approaches; hand off through a written plan file and a fresh session (unmeasured)

## History
- 2026-11-16 b53: created from Breunig's context-engineering post; persist-state-before-context-loss is the general case, this adds the trigger (fixation) and why compaction fails it
- 2026-11-16 b58: refined with the Claude Code best practices page; statement unchanged
- 2026-11-17 b74: wrong-path-runs-as-long attached as evidence+ from the trajectory study (2511.00197); statement unchanged
- 2026-11-17 b91: Implementations line from SWE-Milestone
- 2026-11-18 b160: Implementations line from the trailofbits claude-code-config repo study; statement unchanged
