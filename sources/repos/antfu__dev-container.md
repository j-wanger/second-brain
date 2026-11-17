---
repo: antfu__dev-container
url: https://github.com/antfu/dev-container
commit: e1c597455ad74067ac49ee162241b3b06b08c08e
studied: 2026-11-16
files_read: [README.md, AGENTS.md, plans/agent-container-migration.md, skills/dev-container/SKILL.md, services/broker/addon.py, services/broker/rules.py, src/secrets.ts, src/generate.ts, src/compose.ts, src/report.ts, src/cli.ts, docs/errors/README.md]
---
A CLI that turns a small config into a Docker Compose stack where coding agents run on an internal network whose only exit is a mitmproxy broker; the broker holds the real tokens and swaps them in at egress, so the agents only ever see placeholders.

## Items

### 1. technique: Agents get a fresh random placeholder per run instead of the token; an egress proxy swaps in the real value only over HTTPS and only toward the secret's bound hosts, checked against the CONNECT target, not the Host header.
file: `src/generate.ts`
>     placeholders: Object.fromEntries(config.secrets.map(s => [s.env, `dc-${s.env}-${randomBytes(8).toString('hex')}`])),
file: `services/broker/rules.py`
>     `host`/`port` MUST be the real upstream target (the CONNECT authority or
>     absolute-form URL), never the client-controlled Host header.
file: `README.md`
> 4. Answers `403` when a placeholder is sent to any other host, appears in a URL, is stale, or a rule denies the request. It logs a JSON line either way.

### 2. technique: Per-secret method/path rules, first match wins, with paths decoded and `//`, `.`, `..` resolved before matching, so an agent cannot reach a denied endpoint through an encoded variant.
file: `services/broker/rules.py`
> def request_path(url):
>     """The path a server will most likely act on: decoded once, with `//`, `.` and `..` resolved."""
>     path = re.sub("/+", "/", "/" + unquote(urlsplit(url).path))
>     return posixpath.normpath(path)
file: `services/broker/rules.py`
>     def permits(self, method, path):
>         """First matching rule wins; a request no rule matches is allowed."""

### 3. technique: The agent network is Docker `internal: true`, so the broker is the only route out; the egress allowlist is also enforced at CONNECT time because non-HTTP tunnels never reach the request hook.
file: `src/compose.ts`
>       // `caged` has no route out: the broker is the only way to reach anything.
>       networks: {
>         caged: { internal: true },
file: `services/broker/addon.py`
>         # Tunnels that turn out not to carry HTTP are relayed as raw TCP without
>         # reaching `request`, so the allowlist must also hold at CONNECT time.

### 4. technique: A blocked request's response body is a diagnostic with a stable code, the reason and a fix that says whether the agent can fix it or must ask for a host-side change.
file: `services/broker/rules.py`
> HOST_SIDE = "This is configured on the host in dev-container.config.ts; it cannot be changed from inside the container"
file: `services/broker/rules.py`
>     def render(self):
>         """Same layout as nostics' plain formatter, so agents read one format everywhere."""
file: `README.md`
> The broker answers blocked requests in the same format, with an `x-dev-container-diagnostic` header, so an agent inside the cage learns why a request failed and whether it can fix that itself or has to ask for a host-side change.

### 5. technique: The CLI switches its error output to one JSON object per diagnostic when it detects it is being run by an AI agent, so the agent can act on the `fix` field without parsing prose.
file: `src/report.ts`
> /** Agents get one JSON object per diagnostic so they can act on `fix` without parsing prose. */
> export function wantsJson(flag: boolean): boolean {
>   return flag || process.env.DEV_CONTAINER_JSON === '1' || isAgent
> }

### 6. instance: A shipped agent skill encodes a repair loop (generate --json, apply each fix, repeat) and a who-fixes-it table for each block code, forbidding retries with reshaped paths. (unmeasured)
file: `skills/dev-container/SKILL.md`
> | `DEV_CONTAINER_B5007` | you or the host | The secret's `rules` deny this method and path. Do the task another way; do not retry with an encoded or reshaped path. If it must be allowed, ask the user to change that secret's `rules`. |
file: `skills/dev-container/SKILL.md`
> - **Inside the cage**, you cannot change the config and never see real tokens. Placeholders are expected; never try to obtain the real value.

### 7. idea: Split secrets by whether the agent only passes them along (broker them, placeholder in the sandbox) or must hold them itself (model API keys, OAuth logins); token brokering stops token exfiltration, not data exfiltration.
file: `README.md`
> | Use for | tokens agents only pass along: GitHub, npm, internal APIs | values a process must hold itself: model API keys, OAuth logins, an orchestrator's own password |
file: `README.md`
> - **Open egress is the default.** It stops tokens from leaving, not data. A caged process can still send anything it can read, including cage-visible secrets, to any host. With `egress: { policy: 'allowlist' }` the broker also refuses CONNECT tunnels to unlisted hosts, so raw TCP is held to the list too.
