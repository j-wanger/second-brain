---
repo: NVIDIA__OpenShell
url: https://github.com/NVIDIA/OpenShell
commit: ba302a6b0481ae02b647a5c84302aa201199f9da
studied: 2026-11-16
files_read: [README.md, rfc/0002-agent-driven-policy-management/README.md, rfc/0009-supervisor-middleware/README.md, crates/openshell-supervisor-process/src/skills/policy_advisor.md, crates/openshell-supervisor-network/src/policy_local.rs, crates/openshell-supervisor-network/src/l7/rest.rs, crates/openshell-server/src/grpc/policy.rs, crates/openshell-prover/README.md, crates/openshell-core/src/secrets.rs, crates/openshell-core/src/provider_credentials.rs, crates/openshell-sandbox/README.md, providers/README.md, telemetry/2026-08-10.md, scripts/agents/gator/README.md, examples/supervisor-middleware-content-guard/README.md, .claude/agent-memory/principal-engineer-reviewer/MEMORY.md]
---
A sandbox runtime for autonomous agents: kernel-level confinement, a policy-checking egress proxy, credential injection at approved endpoints, and an agent-driven loop for proposing and approving policy changes.

## Items

### 1. technique: A denied HTTP request returns a machine-readable body with `next_steps` and guidance telling the agent not to stop, but to read a local skill, submit a narrow policy proposal, wait for reload, then retry.
file: `crates/openshell-supervisor-network/src/policy_local.rs`
> pub const AGENT_GUIDANCE: &str = "OpenShell blocked this request with sandbox policy. If the user's task still needs this network action, do not stop here: read /etc/openshell/skills/policy_advisor.md, submit the narrowest policy proposal to http://policy.local/v1/proposals, wait for approval and `policy_reloaded: true`, then retry the original request.";
file: `crates/openshell-supervisor-network/src/l7/rest.rs`
> body.insert(
>         "next_steps".to_string(),
>         crate::policy_local::agent_next_steps(context.agent_proposals_enabled),
>     );

### 2. technique: The in-sandbox agent gets a local API (current policy, recent denials, proposals) and a long-poll wait endpoint; a reviewer's rejection reason and the prover verdict come back so the agent revises and resubmits instead of hitting a dead end.
file: `crates/openshell-supervisor-process/src/skills/policy_advisor.md`
> - `GET /v1/proposals/{chunk_id}/wait?timeout=<seconds>` — block on this
>   proposal until the developer decides or the timeout expires. Default
>   60s, clamped [1, 300]. On timeout you get `status: "pending"` plus
>   `timed_out: true`.
file: `crates/openshell-supervisor-process/src/skills/policy_advisor.md`
> `validation_result` is the prover's verdict, which often explains
>      a reject driven by automated checks. If either has content, address
>      the specific feedback and submit a revised proposal.

### 3. idea: An agent may draft its own permission changes because it has the most task context, but it must never approve them; ceilings, trust decisions and approval thresholds are computed outside the sandbox and hidden from the agent.
file: `rfc/0002-agent-driven-policy-management/README.md`
> - agents have the most task context and can often draft narrower changes than humans
file: `rfc/0002-agent-driven-policy-management/README.md`
> - Allowing an in-sandbox agent to self-approve or unilaterally apply its own policy changes.
file: `rfc/0002-agent-driven-policy-management/README.md`
> Ceiling evaluation, trust decisions, and automatic-apply eligibility should be computed outside the sandbox.

### 4. technique: An SMT (Z3) prover runs on baseline and merged policy and reports only new findings in four categorical classes; an empty delta auto-approves (opt-in) with actor `system:auto`, any finding sends the change to a human.
file: `crates/openshell-prover/README.md`
> The first two are unconditional risks. The latter two are *delta*
> properties — the gateway runs the prover on both the baseline policy
> and the merged policy and surfaces only the new paths.
file: `crates/openshell-supervisor-process/src/skills/policy_advisor.md`
> When auto-approval is enabled and the prover finds nothing new, the
> gateway approves the chunk with actor `system:auto` and the
file: `crates/openshell-server/src/grpc/policy.rs`
> /// (`mechanistic` or `agent_authored`). The audit copy says "auto-approved:
> /// no new prover findings" — never "safe" — because the claim is about the
> /// prover's reasoning, not the world.

### 5. technique: A deterministic mapper drafts a broad L4 rule from each deny; a narrower agent-authored proposal for the same host, port and binary automatically rejects the pending mechanistic draft as superseded.
file: `crates/openshell-server/src/grpc/policy.rs`
> let reason = format!("superseded by chunk {new_chunk_id}");
file: `crates/openshell-supervisor-process/src/skills/policy_advisor.md`
> If you see a pending mechanistic L4 draft you can do better than, just
> submit a refined L7 proposal for the same `(host, port, binary)`. The
> gateway will automatically reject the mechanistic draft with reason
> "superseded by chunk X" — no extra cleanup or `supersedes_chunk_id` needed.

### 6. technique: Agents see only placeholder credentials (`openshell:resolve:env:` prefix); the proxy resolves placeholders only for credentials bound to the concrete request endpoint, and scans streamed bodies so a split marker cannot slip through.
file: `crates/openshell-core/src/secrets.rs`
> const PLACEHOLDER_PREFIX: &str = "openshell:resolve:env:";
file: `crates/openshell-core/src/provider_credentials.rs`
> /// Resolve provider placeholders only for credentials bound to this
>     /// concrete request endpoint. The view is created from one atomic state
>     /// snapshot and shares underlying resolver material.
file: `README.md`
> Agents never see real credentials; OpenShell adds them only to requests bound for approved endpoints.

### 7. finding: Two-week fleet telemetry: ~67% of policy decisions approved (~16.5k approved vs ~8.2k rejected); 4,220,436 actions denied across 556,389 sandboxes created.
file: `telemetry/2026-08-10.md`
> **Policy.** Roughly 67% of policy decisions were approved this period (~16.5k approved vs ~8.2k rejected). Of denied sandbox connections, ~93% fell under the "Connect Policy" deny group, with "Bypass" denials near zero.
file: `telemetry/2026-08-10.md`
> | Sandboxes created | 556,389 | 556,370 | +0.0% |
file: `telemetry/2026-08-10.md`
> | Actions denied | 4,220,436 | 3,505,237 | +20.4% |
limits: anonymous opt-out telemetry, aggregate counts only, two-week window; policy decision figures are approximate; does not separate agent-authored from mechanistic proposals.

### 8. instance: Egress content middleware (e.g. a privacy guard) inspects, redacts or blocks request content after network policy allows the destination, because destination control alone cannot stop prompts or uploads leaking data (unmeasured).
file: `rfc/0009-supervisor-middleware/README.md`
> OpenShell already controls *where* a sandbox can connect. The supervisor enforces network policy on every outbound connection and only allows egress to approved endpoints. Today, that control stops at the destination: once a connection is allowed, the request can carry any payload.

### 9. instance: A headless repo-maintenance agent receives its task prompt assembled in memory on stdin each cycle, never from an agent-writable file, while the docs state this is not a security boundary (unmeasured).
file: `scripts/agents/gator/README.md`
> The supervisor assembles the prompt once in memory and sends it to each harness cycle on stdin; cycles do not read task instructions from an agent-writable file.
file: `scripts/agents/gator/README.md`
> This separates reusable tooling from per-run instructions; it does not make prompt instructions a security boundary.
