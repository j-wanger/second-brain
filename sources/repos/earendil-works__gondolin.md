---
repo: earendil-works__gondolin
url: https://github.com/earendil-works/gondolin
commit: 6b381a9fd1c353e80cc9b4cf35474b6909703a16
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/security.md, docs/secrets.md, docs/network.md, docs/limitations.md, docs/vfs.md, host/src/http/hooks.ts, host/src/qemu/network-stack.ts, host/src/qemu/dns.ts, host/src/vfs/shadow.ts, host/src/build/trufflehog.ts, host/examples/confirm-bash.ts, host/examples/pi-gondolin.ts, host/examples/magic-git-bash.ts]
---
A sandbox for agent-generated code: local Linux micro-VMs (QEMU or krun) whose network and filesystem I/O is mediated by host-side TypeScript policy, so the guest can use credentials and the network without holding secrets or reaching arbitrary destinations.

## Items

### 1. idea: Treat agent-run code as adversarial and put the enforcement point outside it; agents actively probe sandboxes, and any allowed egress host is an exfiltration channel for whatever the guest can read.
file: `docs/security.md`
> Gondolin exists to provide a playground for an agent to work with.  Agents are
> tricky because they are great reverse engineers and given the right prompts, they
> can be quite inventive in trying to escape their sandboxes.
file: `docs/network.md`
> The guest should be treated as adversarial: the host is the enforcement point.
file: `docs/secrets.md`
> - Treat allowed hosts as trusted egress: guest-readable data can be uploaded there

### 2. technique: The sandbox gets only random placeholders in env vars; the host proxy swaps in real secret values in outbound headers (including decoded Basic auth) only for that secret's allowed hosts, and blocks placeholders sent elsewhere.
file: `docs/secrets.md`
> 1. The host generates placeholders (by default: `<random-marker>.<normalized_secret_name>`)
> 2. You pass `env` + `httpHooks` into `VM.create(...)`
> 3. The guest only sees placeholders in env vars
> 4. On outbound HTTP, the host replaces placeholders with real values (only for allowed hosts)
file: `host/src/http/hooks.ts`
> function replaceSecretPlaceholdersInHeaders(
>   incomingHeaders: Headers,
>   hostname: string,
>   entries: SecretEntry[],
>   context: SecretReplacementContext,
> ): Headers {
file: `host/src/http/hooks.ts`
>     // Basic auth uses base64 encoding of `username:password`, so placeholders
>     // won't appear in the header value directly.
file: `host/src/http/hooks.ts`
>     // Defense-in-depth: if the request already contains real secret values (eg: because
>     // it was constructed from a redirected hop), make sure we still enforce per-secret
>     // destination allowlists.

### 3. technique: Placeholder hygiene is enforced at setup: a placeholder may not equal its secret, duplicate another, or be a substring of another, since exact-byte substitution would otherwise misfire.
file: `host/src/http/hooks.ts`
>   if (value === placeholder) {
>     throw new Error(`secret value must not equal placeholder: ${name}`);
>   }
> 
>   for (const entry of existingEntries) {
>     if (placeholder === entry.placeholder) {
>       throw new Error(`duplicate secret placeholder: ${placeholder}`);
>     }
>     if (
>       placeholder.includes(entry.placeholder) ||
>       entry.placeholder.includes(placeholder)
>     ) {
file: `docs/secrets.md`
> Custom placeholders must be high-entropy, unique values. Gondolin matches the
> exact placeholder bytes in outbound headers (and query strings when enabled), so
> low-entropy placeholders can collide with normal request data or other secret
> values and cause unintended substitution, request blocking, or skipped
> substitution.

### 4. technique: Egress is mediated by a userspace network stack, not NAT: each TCP flow is sniffed and only HTTP, TLS (MITM'd and replayed via fetch) or configured SSH pass; unknown protocols and HTTP CONNECT are rejected, so the guest cannot tunnel.
file: `host/src/qemu/network-stack.ts`
>     return { status: "deny", reason: "unknown-protocol" } as const;
file: `host/src/qemu/network-stack.ts`
>             if (classification.isConnect) {
>               this.rejectTcpFlow(session, key, nextAck, "connect-not-allowed");
>               return;
>             }
file: `docs/security.md`
>         - For `http` flows, the host parses the request and replays it using `fetch` (undici).
>         - For `tls` flows, the host performs a **TLS MITM** (see below) to recover the HTTP request, then replays via `fetch`.

### 5. technique: Default DNS is synthetic: the host answers A/AAAA itself with fixed addresses and never queries upstream, closing DNS as an exfiltration channel; policy is checked on host-side resolution at connect time, which defeats DNS rebinding.
file: `docs/network.md`
>     - `synthetic` (default)
>         - No upstream DNS; the host replies directly with synthetic answers
>         - Responses are only generated for normal-looking queries, and only for `A` / `AAAA` questions
>         - This prevents using DNS as a network egress channel
file: `host/src/qemu/dns.ts`
>   // For synthetic responses we only ever answer the first question.
file: `docs/security.md`
>         - When using the default `fetch`, Gondolin installs a custom undici dispatcher with a guarded `lookup()` (`createLookupGuard()`), which re-checks `isIpAllowed()` against IPs selected during connection establishment.

### 6. technique: A shadowing filesystem layer hides secret files (e.g. .env) from a mounted workspace as ENOENT, also checks the realpath to block symlink bypasses, and can redirect writes to an in-memory layer.
file: `host/src/vfs/shadow.ts`
>   /**
>    * If true, additionally consult `backend.realpath()` and apply shadow policy to the resolved path
>    *
>    * This blocks trivial symlink bypasses (e.g. `ln -s .envrc x; cat x`).
file: `docs/vfs.md`
> - Read-ish operations behave as if the entry does not exist (ENOENT)
> - Shadowed entries are omitted from `readdir` results
> - Write operations can either be denied or redirected to an in-memory upper
>   layer

### 7. technique: Ask-on-first-contact egress: the first request to each hostname blocks while a human is prompted (allow host, allow wildcard, deny; default deny), and the decision is memorized for the VM's lifetime.
file: `host/examples/confirm-bash.ts`
>  * - Decisions are memorized for the lifetime of the VM (this process)
>  * - While a prompt is open, the triggering request is blocked awaiting the
>  *   async allow/deny decision
file: `host/examples/confirm-bash.ts`
>           const decision = await runPrompt();
>           const allow = decision !== "deny";
> 
>           if (decision === "wildcard") {
>             const wc = wildcardFor(hostname);
>             if (wc) httpDecisions.set(`${wc}:${port}`, true);
>           }
>           httpDecisions.set(key, allow);

### 8. technique: A coding agent's read/write/edit/bash tools are re-implemented to run inside the VM, with host paths mapped into /workspace and any path escaping the workspace rejected.
file: `host/examples/pi-gondolin.ts`
>  * This extension overrides pi's built-in `read`/`write`/`edit`/`bash` tools so
>  * they execute inside a Gondolin micro-VM instead of on the host.
file: `host/examples/pi-gondolin.ts`
>   if (rel.startsWith("..") || path.isAbsolute(rel)) {
>     throw new Error(`path escapes workspace: ${localPath}`);
>   }

### 9. instance: An AGENTS.md rule written after agents destroyed uncommitted work: never git checkout/restore without explicit approval (unmeasured).
file: `AGENTS.md`
> **Do NOT run `git checkout` or `git restore` on files without explicit user approval.** If you notice uncommitted changes that seem unrelated to your task, ask the user before discarding them. Previous sessions have had agents accidentally reset intentional working-tree changes.
