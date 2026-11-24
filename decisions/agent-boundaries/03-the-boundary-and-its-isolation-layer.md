---
id: agent-boundaries/3
theme: agent-boundaries
question: The boundary and its isolation layer
status: proposed
ideas:
- fixed-boundary-over-approvals
- isolation-layer-matches-threat
- permission-rules-match-the-harm
---
**Default:** replace per-action approval with a fixed boundary the agent runs freely inside, with both filesystem and network limits [[fixed-boundary-over-approvals]]. A command allowlist is guidance, not containment [[allowlist-is-not-containment]]. Write rules over what decides the harm: resolved path, endpoint and method, argument origin [[permission-rules-match-the-harm]]. Pick the isolation layer by what the code might do; code an attacker may steer gets its own kernel [[isolation-layer-matches-threat]]. Close every channel: DNS carried traffic under a proxy block [[dns-channel-open-under-proxy-block]], so allowlist the resolver too [[allowlist-dns-resolver]].
**Why:** approvers stop reading [[approval-prompts-mostly-approved]], while a boundary can contain a successful injection; containers with escape surfaces open were reliably escaped [[misconfigured-containers-escaped]].
**Changes when:** the harm turns on content, meaning or data flow, which a boundary pattern cannot encode [[rules-need-conditions-patterns-cannot-encode]]; a path gate could not tell tampering from a test edit [[path-gate-let-test-deletion-through]]. Those actions keep a per-action gate (next decision).

## History
- 2026-11-23: extracted verbatim from themes/agent-boundaries.md section 3; ideas placed by the principles dry run (review/principles/)
