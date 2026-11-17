---
repo: e2b-dev__E2B
url: https://github.com/e2b-dev/E2B
commit: fd72526782d379cbb8ee71c3297bfb2ce3be82ce
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, spec/README.md, skills/stripe-projects/SKILL.md, packages/js-sdk/src/sandbox/sandboxApi.ts, packages/js-sdk/src/sandbox/iam.ts, packages/js-sdk/src/sandbox/index.ts, packages/js-sdk/src/secret.ts, packages/js-sdk/src/retry.ts]
---
SDKs (JS, Python), CLI and code-interpreter/desktop packages for E2B, a cloud service that runs AI-generated code in isolated sandboxes; the sandbox runtime itself lives in a separate repo, so this one shows the client-side contract.

## Items

### 1. technique: Credentials never pass through the agent's code: network transforms reference placeholder strings like `${e2b.identity.tokens.<name>}` that the egress proxy swaps for a freshly minted token per request; unregistered names throw client-side
file: `packages/js-sdk/src/sandbox/sandboxApi.ts`
> * Context passed to a {@link SandboxNetworkRule} `transform` callback. Its
>  * values are literal placeholder strings that the egress proxy resolves per
>  * request, so the secret itself never leaves the platform.
file: `packages/js-sdk/src/sandbox/iam.ts`
> /**
>  * The placeholder the egress proxy replaces with a freshly minted token. The
>  * spelling is fixed by the backend: a placeholder can only select a persisted
>  * named token, never an inline audience or claim.
>  */
> function iamTokenPlaceholder(name: string): string {
>   validateIamTokenName(name)
> 
>   return `\${e2b.identity.tokens.${name}}`
> }
file: `packages/js-sdk/src/sandbox/iam.ts`
>  * `tokenNames` are the workload tokens the request registers. Referencing any
>  * other name throws: the proxy never turns an unregistered name into a token, so
>  * a typo would surface as a confusing auth failure at the destination instead of
>  * an error here.

### 2. instance: Sandbox egress is an allow/deny policy where registering a host for header injection does not open it; deny-all plus an allowlist of rule hosts is the documented pattern (unmeasured)
file: `packages/js-sdk/src/sandbox/sandboxApi.ts`
>    * Registering a host here does not allow egress on its own — the host must
>    * also appear in {@link allowOut}. Hosts registered here are exposed to the
>    * `allowOut`/`denyOut` callbacks via `rules`.
file: `packages/js-sdk/src/sandbox/sandboxApi.ts`
>    * Filtering runs first, so a connection {@link denyOut} blocks never reaches
>    * the proxy, and per-host {@link rules} transforms still apply before the
>    * connection is dialed. Omit it to send the sandbox's traffic out directly.

### 3. technique: Tools served from inside the sandbox: with `mcp` set, the SDK starts an MCP gateway in the sandbox under a random per-sandbox access token and kills the sandbox if the gateway fails to start
file: `packages/js-sdk/src/sandbox/index.ts`
>     if (sandboxOpts?.mcp) {
>       sandbox.mcpToken = crypto.randomUUID()
>       try {
>         await sandbox.commands.run(
>           `mcp-gateway --config ${shellQuote(JSON.stringify(sandboxOpts.mcp))}`,
>           {
>             user: 'root',
>             envs: {
>               GATEWAY_ACCESS_TOKEN: sandbox.mcpToken ?? '',
>             },
>           }
>         )
>       } catch (error) {
>         await sandbox.kill().catch(() => undefined)

### 4. instance: Agent environments are paused rather than killed at timeout, with a choice between full memory snapshots (transparent auto-resume on traffic) and filesystem-only snapshots (cold boot, explicit resume) (unmeasured)
file: `packages/js-sdk/src/sandbox/sandboxApi.ts`
>        * With `'filesystem'`, the auto-pause drops the in-memory state and
>        * persists only the filesystem; resuming such a sandbox cold-boots
>        * (reboots) it from disk, losing running processes and open connections.
file: `packages/js-sdk/src/sandbox/sandboxApi.ts`
>        * `'filesystem'` cannot be combined with `autoResume`: auto-resume wakes a
>        * paused sandbox on inbound traffic by restoring its memory snapshot in
>        * place, so the request that woke it hits an already-running process.

### 5. instance: A running sandbox can be forked into 1 to 20 copies from one snapshot, each succeeding or failing independently, which supports branching an agent's environment (unmeasured)
file: `packages/js-sdk/src/sandbox/sandboxApi.ts`
>    * Number of forked sandboxes to create. Must be an integer between 1 and 20.
>    * When omitted, the field is left off the request and the API default applies.
>    *
>    * All forks boot from the same snapshot — the snapshot is captured once
>    * regardless of count. Each fork succeeds or fails independently; the
>    * outcome of each is reported in its entry of the returned array.

### 6. instance: An agent skill tells the agent how to handle secrets: never print them, do not trust redacted JSON output as a key source, read only needed variables and never source `.env` as shell code (unmeasured)
file: `skills/stripe-projects/SKILL.md`
> - Do not print secret values. `stripe projects env --json` can return redacted placeholders, so do not use it as the source for a runnable `E2B_API_KEY`. Pull the managed env file, then read only the needed E2B variables into the command environment without echoing them.
file: `skills/stripe-projects/SKILL.md`
> Export the E2B API key before using the E2B CLI or SDK. Prefer `stripe projects env --pull --yes` for command execution because JSON output may redact secret values. Read only the variables you need from `.env`; do not source `.env` as shell code:

### 7. instance: The repo's agent instructions demand parity across language SDKs and forbid hand-editing synced specs, pointing the agent at the regeneration command instead (unmeasured)
file: `AGENTS.md`
> When modifying the SDK packages, ensure equivalent changes are applied to both JS as well as sync and async Python implementations.
> Never edit the API, envd, or volume-content specs in spec/ by hand; they are synced with Copybara from e2b-dev/runtime and e2b-dev/belt at the commits pinned in spec/runtime-ref and spec/belt-ref (see copy.bara.sky and spec/README.md). To update the specs, bump the pins and re-run `make codegen`, which re-fetches them before generating.
