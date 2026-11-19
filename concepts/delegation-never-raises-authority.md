---
name: A delegated agent never holds more authority than its delegator
aliases: [delegation attenuation, child authority bound by parent]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: work-split-across-agents, role: also}
relations:
  - {to: judgment-only-narrows-the-guard, type: overlaps, why: "shared: a later layer may only narrow what was allowed, never widen it; differs: here the narrowing layer is a delegated agent, not model judgment beside a code guard"}
  - {to: agent-drafts-own-boundary-change, type: overlaps, why: "shared: the agent cannot raise its own authority; differs: there it may ask for more, and an approver outside its reach may grant it"}
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: the limit is checked outside the agent that would exceed it; differs: this bounds a child's scope, risk and side effects by its parent's, not budget and stop"}
---
When an agent delegates work to another agent, the child may keep or reduce the delegator's scope, risk level and side effects, never raise them. Check it outside the agents at each handoff.

## Implementations
- sources/repos/Agile-V__agile_v_skills.md: Agile V's delegation contract states that delegation may preserve or reduce authority but never increase it, for multi-agent handoffs (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: a relay agent approving for an away user picks only one-time options for low and normal risk, never allow-always, and never a high-risk one without the user's yes (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: user turns carried into a sub-agent count only as answers to the message shown just before them and never confirm an action the delegating prompt introduces; a trim marker flags missing standing instructions (unmeasured)
- sources/repos/enes-alatas__spool.md: an operator's managing agent gets its own token scoped by a tool server offering only list, pause and resume, expiring after 90 days, and may resume only loops an agent paused (unmeasured)
- sources/repos/eous__turnstone-memory.md: sub-agents run the main session's approval, truncation and guard paths, since an agent-only path skipped the intent judge, admin deny policies and smart approvals the main session applies (unmeasured)
- sources/repos/githubnext__gh-cao.md: only orchestrators discover targets and dispatch; each worker gets one target, read-only tools and declared outputs, may not escalate mode, and on missing facts fails, skips or reports incomplete, never inferring broader authority (unmeasured)
- sources/repos/langchain-ai__deepagents.md: a filesystem tool allowlist is re-applied to every child; a precompiled sub-agent that cannot take it is refused (unmeasured)
- sources/repos/tintinweb__pi-subagents.md: a child keeps its own tools, so a read-only agent can write and run commands through a listed child; default-off nesting, an allowlist and a depth cap of 2 only limit that union (the case to avoid, unmeasured)

## History
- 2026-11-17 f-b87: created (verifier b87, log 13079): b87 attached delegation-only-attenuates to limits-outside-the-agent, which holds budget and stop switches, while its own why said no item bounds a child's authority by the parent's, which makes the outcome new; delegation-only-attenuates moved here as its technique
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b100: overlaps relation to agent-drafts-own-boundary-change added (OpenShell repo study); statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator relay rules; statement unchanged
- 2026-11-17 b123: Implementations line from the spool repo study
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b128: refined with the Central Agentic Ops repo study; statement unchanged
- 2026-11-18 b137: refined with the deepagents repo study; statement unchanged
- 2026-11-19 f-owner: case-to-avoid line from the pi-subagents repo study (owner ruling 2026-11-19: such lines do not count toward the word cap; verifier b172, log 21271); nested-delegation-off-allowlist-depth-cap dropped; statement unchanged
