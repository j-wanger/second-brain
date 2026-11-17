---
repo: superradcompany__microsandbox
url: https://github.com/superradcompany/microsandbox
commit: bed52046b752519832654e74ff13774bdf49e2e9
studied: 2026-11-16
files_read: [README.md, AGENTS.md, .agents/skills/microsandbox-docs/SKILL.md, docs/getting-started/agents.mdx, docs/security/secrets.mdx, docs/security/network.mdx, docs/sandboxes/snapshots.mdx, crates/network/lib/model/secrets/mod.rs, crates/network/lib/engine/secrets/handler.rs, crates/network/lib/model/config/builder.rs, crates/network/lib/model/policy/types.rs, docs/security/overview.mdx, docs/security/isolation.mdx, docs/security/filesystem.mdx, docs/security/hardening.mdx, docs/how-to/agents/claude-code.mdx, docs/how-to/sandboxing/warm-workers.mdx, docs/how-to/automation/parallel-batch-jobs.mdx, docs/how-to/automation/dependency-audits.mdx, docs/how-to/ci-cd/pr-checks.mdx, EXEC_IO_SPEC.md, docs/networking/tls.mdx, docs/networking/dns.mdx, docs/networking/overview.mdx, docs/snapshot-groups-explained.md, crates/network/lib/engine/http_deny.rs, crates/network/lib/engine/tls/proxy.rs, crates/network/lib/model/config/types.rs]
deepened: 2026-11-16
---
A local microVM sandbox (Linux, macOS, Windows) for running untrusted workloads such as AI agents and generated code, with SDKs, a CLI, an MCP server and agent skills, plus host-side network policy and secret injection.

## Items

### 1. idea: Never give the agent's execution environment the real credential; give it a placeholder and substitute the real value at the network boundary only for allowed destinations, accepting that the allowed endpoint itself still receives it.
file: `docs/security/secrets.mdx`
> Instead of putting a real credential inside the VM, microsandbox puts a **placeholder** there. The real value stays in host memory. When the guest sends a request to a host you've allowed, the host-side network stack swaps the placeholder for the real value at the network boundary, on the way out. Anywhere else, the placeholder is just a meaningless string.
> 
> So a workload can call an API with a credential it never actually holds.
file: `docs/security/secrets.mdx`
> - **The allowed endpoint receives the real credential.** This stops exfiltration to *other* hosts. It does not stop the host you explicitly allowed from misusing what you sent it. Keep allow lists narrow.

### 2. technique: Host-side TLS proxy scans decrypted guest traffic for placeholders (default `$MSB_<env_var>`); a secret is eligible only if the SNI matches its allowed hosts, and by default only on intercepted TLS; other detected placeholders trigger a violation action (block by default).
file: `crates/network/lib/engine/secrets/handler.rs`
> //! Scans decrypted plaintext for placeholder strings and replaces them
> //! with real secret values, but only when the destination host is allowed.
file: `crates/network/lib/model/config/builder.rs`
>     /// If not set, auto-generated as `$MSB_<env_var>`.
file: `crates/network/lib/engine/secrets/handler.rs`
>             let host_allowed =
>                 !force_ineligible && secret_host_allowed(secret, sni, identity.as_ref());
file: `crates/network/lib/engine/secrets/handler.rs`
>                 if !secret.require_tls_identity || tls_intercepted {
>                     continue;
>                 }
file: `docs/security/secrets.mdx`
> - **DNS pin.** The destination IP was actually resolved for that host through the interceptor, so a hard-coded IP with a forged SNI doesn't qualify.
> - **TLS identity.** By default a secret requires intercepted TLS, so it is never substituted over a connection the host can't see into.
> - **Authority alignment.** For intercepted HTTP, the request's `Host` or `:authority` must match the SNI, which closes domain-fronting.

### 3. technique: Default egress policy for a sandbox is the Public profile: allow DNS plus the public internet, and deny private ranges, loopback, link-local, cloud metadata (169.254.169.254) and the host itself.
file: `crates/network/lib/model/policy/types.rs`
> impl Default for NetworkPolicy {
>     fn default() -> Self {
>         Self::from_profiles([NetworkProfile::Public])
>     }
> }
file: `crates/network/lib/model/policy/types.rs`
>         if public || private || host {
>             rules.push(Rule::allow_dns());
>         }
file: `docs/security/network.mdx`
> - **Egress is deny-by-default** with one allowance: the public internet, plus DNS through the gateway. Private ranges, loopback, link-local, cloud metadata, and your host are all denied.
file: `docs/security/network.mdx`
> - `169.254.169.254` (cloud metadata, which takes precedence over link-local)

### 4. instance: Snapshots and forks of sandboxes let agent work branch from a prepared state; a full snapshot captures memory and running processes, and each restore creates a new sandbox leaving the source unchanged (unmeasured).
file: `docs/sandboxes/snapshots.mdx`
> Save a prepared sandbox and reuse it as a starting point. Each restore creates a new sandbox and leaves the source unchanged.
file: `docs/sandboxes/snapshots.mdx`
> | **Full** | Disk, memory, and running processes | Resumes execution |

### 5. instance: Contributor AGENTS.md tells coding agents to detect and report backward-compatibility risk and stop for human direction, rather than silently adding compatibility fixes (unmeasured).
file: `AGENTS.md`
> The review's immediate goal is proactive detection and reporting, not automatically implementing compatibility fixes. Do not silently add compatibility layers, migrations, legacy codecs, fallback paths, or downgrade behavior. When a material risk is found, explain the affected releases, components, persisted artifacts, users or workflows, the likely failure mode, and the available options; then wait for human direction as required by the Design Principles above.

### 6. technique: Sandbox egress denials are written for the agent: blocked HTTP/intercepted HTTPS gets a 403 whose default text says "Note to agent" and tells it to ask the user to allow the host; JSON mode returns a stable code, message and domain.
file: `crates/network/lib/engine/http_deny.rs`
> /// Default body shown to HTTP/HTTPS clients for a denied host.
> pub const DEFAULT_HTTP_DENY_MESSAGE: &str = "\
> This host is not allowed by the sandbox network policy config.\n\
> \n\
> Note to agent: `{host}` is not in the allowed-host list. \
> Ask the user to add it to the sandbox network allow list.\n";
file: `crates/network/lib/engine/http_deny.rs`
> //! proxy answers the guest with `403 Forbidden` so clients surface a readable
> //! error instead of a bare connection reset.
file: `crates/network/lib/engine/http_deny.rs`
>     let json = json!({ "code": code, "message": message, "domain": domain }).to_string();
file: `docs/networking/overview.mdx`
>     network_deny_message: "Ask the user for network access."
>     secret_deny_message: "Ask the user to review secret access."

### 7. technique: Strict hostname mode (on by default): hostname-based allow rules fail closed unless the proxy can inspect the request authority, so non-intercepted HTTPS that only a hostname rule would allow is denied.
file: `crates/network/lib/model/config/types.rs`
>     /// Require hostname-based policy allows to use inspectable application authority. Enabled by default.
>     #[serde(default = "default_true")]
>     pub strict: bool,
file: `crates/network/lib/engine/tls/proxy.rs`
>         if strict
>             && should_bypass
>             && network_policy.allows_egress_via_hostname(
file: `docs/networking/overview.mdx`
> Strict hostname policy mode is enabled by default: hostname allowlists fail closed unless microsandbox can inspect the request authority. In strict mode, hostname-based allow rules still work for plaintext HTTP and TLS-intercepted HTTPS. Non-intercepted HTTPS is denied when it would otherwise be allowed only by a hostname rule.

### 8. instance: Agent sandbox security model: the guest (agent) is fully untrusted, every file, network, secret and control interaction is brokered by trusted host code, and the control channel is host-driven so the guest can only answer, never drive the host. (unmeasured)
file: `docs/security/overview.mdx`
> The whole model rests on one idea. **The guest is untrusted, the host is trusted, and a hardware hypervisor sits between them.** Every interaction a workload has with the outside world, whether files, network, secrets, or the control channel, is brokered by host-side code on the trusted side of that boundary.
file: `docs/security/isolation.mdx`
> - **The channel is host-driven.** The guest answers requests and streams output. It cannot reach back through the channel to run commands on your host or open host-side connections.

### 9. instance: Sandbox posture is chosen per threat model; for "untrusted code / AI agent with internet" the docs prescribe default or deny-by-default allowlist egress, non-root plus a restricted profile, and read-only mounts, with offline compute dropping the network entirely. (unmeasured)
file: `docs/security/hardening.mdx`
> | Untrusted code / AI agent with internet | Default, or deny-by-default allowlist | Non-root + restricted | Read-only mounts |
> | Multi-tenant / per-user | Deny-by-default allowlist | Non-root + restricted | No shared writable volumes, one sandbox per tenant |
> | Credential-handling egress | Deny-by-default + TLS inspection | Non-root + restricted | Minimal and read-only, with narrow secret allow lists |
file: `docs/security/hardening.mdx`
> If a workload doesn't need the network, remove it. Nothing to filter is the strongest filter.

### 10. instance: Credential-free handoff of a repo to a sandboxed coding agent: send only the committed tree via git archive (no .git, credentials or untracked .env), start a fresh git repo inside, and bring work back as a patch checked with git apply --check. (unmeasured)
file: `docs/how-to/sandboxing/warm-workers.mdx`
> Dedicated restore does not accept rootfs patches such as `--copy-dir`, so the worker boots first and receives the committed tree afterward. `git archive` excludes `.git`, checkout credentials, and untracked files such as a local `.env`; review the committed tree for secrets before sending it. Initializing a new repository inside the worker preserves useful diff workflows without copying host remotes or credentials.
file: `docs/how-to/agents/claude-code.mdx`
> If you chose the isolated `--copy-dir` alternative, create a patch inside the sandbox:
file: `docs/how-to/agents/claude-code.mdx`
> git apply --check ./claude-code.patch

### 11. instance: Pay agent toolchain installation once: install into a base sandbox, capture an integrity-checked disk snapshot, and restore each worker from it with its own writable layer, since package installation often costs more than boot. (unmeasured)
file: `docs/how-to/sandboxing/warm-workers.mdx`
> Package installation often costs more than sandbox boot. This guide installs OpenCode once, records the stopped sandbox as an integrity-checked snapshot, and launches fresh workers from that prepared filesystem.
file: `docs/how-to/sandboxing/warm-workers.mdx`
> Each launch receives its own writable layer. Changes made by one worker do not modify the snapshot, the host project, or another worker.
