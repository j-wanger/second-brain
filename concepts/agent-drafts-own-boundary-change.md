---
name: The agent may draft its own permission change but never approve it
aliases: [agent-driven policy proposals, propose but not approve]
kind: principle
parent: fixed-boundary-over-approvals
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: delegation-never-raises-authority, type: overlaps, why: "shared: the agent cannot raise its own authority; differs: here it may ask for more, and an approver outside its reach may grant it"}
---
Applied to widening the boundary: the agent may draft the narrowest change it needs, since it holds the task context, but approval, ceilings and auto-approval rules are computed outside its reach and hidden from it.

## Implementations
- sources/repos/NVIDIA__OpenShell.md: OpenShell's RFC 0002 lets the in-sandbox agent submit policy proposals and rules out self-approval; ceiling, trust and auto-apply decisions run in the gateway (unmeasured)
- sources/repos/NVIDIA__OpenShell.md: the reviewer approves the schema-validated rule; the agent's free-text rationale is a hint a compromised agent can lie in (unmeasured)
- sources/repos/NVIDIA__OpenShell.md: an organization-run gateway interceptor can deny every sandbox-authored proposal and block auto-approval, switching agent self-service off (unmeasured)
- sources/repos/SkeinRank__claim-plane.md: each worker's machine-built context pack lists its permissions and tells it to request an intent amendment before widening its write surface (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: leaving plan mode is a tool the model calls when it judges itself ready, gated by a permission prompt whose options set auto-accept or manual approval for the next mode (unmeasured)
- sources/repos/langfuse__langfuse.md: an agent's edits to its own workflow or skill files count as a code-execution policy change: opt-in, limited to named files, never widening tools or permissions, and reported unresolved if they would break an invariant (unmeasured)
- sources/repos/max-sixty__worktrunk.md: a permission hook auto-approves only entering a managed worktree, leaving the human dialog otherwise; an unreachable worktree triggers one escalation with the concrete fix, found by attempting entry (unmeasured)

## History
- 2026-11-17 b100: created from the OpenShell repo study; no idea covered an agent proposing its own boundary change while approval stays outside its reach
- 2026-11-17 b105: refined with the Claim Plane repo study; statement unchanged
- 2026-11-17 f-b100: policy-decisions-two-thirds-approved dropped (verifier b100, log 14436); statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-18 b138: Implementations line from the langfuse repo study; statement unchanged
