---
repo: anthropics__sandbox-runtime
url: https://github.com/anthropics/sandbox-runtime
commit: 98a4016d27609ed34dd1fb43d23ed6efb6eeeb77
studied: 2026-11-16
files_read: [README.md, docs/srt-proxy.md, src/sandbox/sandbox-utils.ts, src/sandbox/sandbox-manager.ts, src/sandbox/credential-sentinel.ts, src/sandbox/resolved-address-guard.ts, src/sandbox/sandbox-config.ts]
---
An OS-level sandbox (Seatbelt on macOS, bubblewrap plus seccomp on Linux, a dedicated account plus WFP on Windows) that wraps agent tool commands and MCP servers with filesystem and proxy-mediated network allowlists, built for Claude Code.

## Items

### 1. idea: Sandboxing an agent's tools needs filesystem and network isolation together; either alone leaves an exfiltration or escape path.
file: `README.md`
> Both filesystem and network isolation are required for effective sandboxing. Without file isolation, a compromised process could exfiltrate SSH keys or other sensitive files. Without network isolation, a process could escape the sandbox and gain unrestricted network access.

### 2. technique: Sandbox denials are fed back to the model: violations recorded per command are appended to the command's stderr inside a `<sandbox_violations>` block, with configurable model-facing reasons naming the sanctioned alternative.
file: `src/sandbox/sandbox-manager.ts`
>   let annotated = stderr
>   annotated += EOL + '<sandbox_violations>' + EOL
>   for (const violation of violations) {
>     annotated += violation.line + EOL
>   }
>   annotated += '</sandbox_violations>'
file: `README.md`
> - `network.deniedDomainReasons` - Optional map from a `deniedDomains` entry (matched by exact string) to a model-facing reason that appears in the `<sandbox_violations>` line when that entry denies a connection — say what is blocked and the sanctioned alternative (e.g. `{"github.com:22": "SSH pushes to GitHub are blocked; use an https:// remote"}`).

### 3. technique: Credential masking: the sandboxed process sees only a random sentinel (`fake_value_<uuid4>`) in place of a secret; the host proxy swaps in the real value on egress, only to that credential's own allowlisted hosts, so the agent can use a key it cannot read.
file: `src/sandbox/credential-sentinel.ts`
>  * A masked credential's real value is replaced inside the sandbox with a
>  * sentinel of the form `fake_value_<uuid4>`. The sandboxed process sees only
>  * the sentinel; the host-side proxy substitutes sentinel→real on egress to
>  * allowlisted destinations. The map lives only in process memory — it is
>  * never written to disk and never logged.
file: `src/sandbox/credential-sentinel.ts`
>  * gated per sentinel: a sentinel is swapped to its real value only when the
>  * destination matches THAT credential's hosts. This prevents laundering
>  * credential A through credential B's allowlisted host by sending A's
>  * sentinel there — the proxy leaves A's sentinel intact on B's host.

### 4. technique: Mandatory write-denies inside otherwise writable workspaces: shell rc files, git hooks and config, IDE folders, `.mcp.json` and `.claude/commands`/`.claude/agents` are always blocked, since writing them yields code execution or agent-config tampering outside the sandbox.
file: `src/sandbox/sandbox-utils.ts`
> /**
>  * Dangerous files that should be protected from writes.
>  * These files can be used for code execution or data exfiltration.
>  */
file: `src/sandbox/sandbox-utils.ts`
>   return [
>     ...DANGEROUS_DIRECTORIES.filter(d => d !== '.git'),
>     '.claude/commands',
>     '.claude/agents',
>   ]

### 5. technique: Name-based network allowlists are backed by a resolved-address check: the proxy resolves an allowed hostname once, drops loopback, link-local or denied addresses, and dials the surviving address, closing DNS-rebinding style bypasses.
file: `src/sandbox/resolved-address-guard.ts`
>  * The domain allowlist decides by name, but whoever controls a permitted
>  * name's DNS records (or any label under a permitted wildcard) decides what
>  * that name resolves to. Without a check on the resolved address, an
>  * allow-listed name can be pointed at the loopback interface, a link-local
>  * address, or address space the embedder considers private, and the proxy
>  * will dial it.

### 6. instance: Policy decision separated from enforcement: the standalone proxy holds no policy and forwards a request only when an external decider process allows it; unknown hosts in the library go to an ask callback and are denied without one. (unmeasured)
file: `docs/srt-proxy.md`
> process, the **decider**, which the host also runs. The proxy holds no
> policy of its own: a request goes out only when the decider allows it.
file: `README.md`
> It is asked about a destination that neither `network.deniedDomains`, nor `network.allowedDomains`, nor a per-command allow list (next section) decided, and it is never asked under `network.strictAllowlist`. Without a callback such a destination is denied.

### 7. instance: Permission-widening sandbox options must come only from trusted user-level config, never from project files in a checked-out repo, or an attacker-authored project can elevate its own sandbox. (unmeasured)
file: `README.md`
> Embedders should only source this option from trusted user-level configuration — never from project-local files in a checked-out repository, which would let an attacker-authored project elevate its own sandbox permissions.

### 8. instance: Fail closed on bad sandbox config: an unreadable or invalid settings file stops srt instead of falling back to defaults, because defaults would silently drop the file's deny rules. (unmeasured)
file: `README.md`
> empty, cannot be read, or does not validate is an error: `srt` says so and
> exits rather than falling back to those defaults, which are a different
> config rather than a weaker one — falling back would drop the file's
> `denyRead`, `allowRead` and credential rules along with everything else it
