---
repo: superradcompany__microsandbox
url: https://github.com/superradcompany/microsandbox
commit: bed52046b752519832654e74ff13774bdf49e2e9
studied: 2026-11-16
files_read: [README.md, AGENTS.md, .agents/skills/microsandbox-docs/SKILL.md, docs/getting-started/agents.mdx, docs/security/secrets.mdx, docs/security/network.mdx, docs/sandboxes/snapshots.mdx, crates/network/lib/model/secrets/mod.rs, crates/network/lib/engine/secrets/handler.rs, crates/network/lib/model/config/builder.rs, crates/network/lib/model/policy/types.rs]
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
