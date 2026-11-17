---
repo: trailofbits__claude-code-devcontainer
url: https://github.com/trailofbits/claude-code-devcontainer
commit: 062e9e778d6255a87d55452f8a546240a28f67f3
studied: 2026-11-16
files_read: [README.md, devcontainer.json, .claude/settings.json, post_install.py, Dockerfile, install.sh]
---
A devcontainer template plus a `devc` helper script for running Claude Code with `bypassPermissions` inside a disposable Docker container, built for security audits of untrusted code.

## Items

### 1. technique: Run the agent with all permission prompts bypassed, but only inside a container whose writable reach is the project directory plus disposable volumes; the post-create script sets bypass mode as the default
file: `post_install.py`
> settings["permissions"]["defaultMode"] = "bypassPermissions"
file: `README.md`
> Running Claude with `bypassPermissions` on your host machine is risky—it can execute any command without confirmation. This devcontainer provides **filesystem isolation**, so unrestricted Claude reaches only your project directory and a disposable container, not the rest of your host.

### 2. technique: Host-executed paths inside the workspace (.git/config, .git/hooks, the .devcontainer config) are bind-mounted read-only, so the sandboxed agent cannot plant code the host later runs; the agent is also denied reading its own container config
file: `devcontainer.json`
> "source=${localWorkspaceFolder}/.devcontainer,target=/workspace/.devcontainer,type=bind,readonly",
>     "source=${localWorkspaceFolder}/.git/config,target=/workspace/.git/config,type=bind,readonly",
>     "source=${localWorkspaceFolder}/.git/hooks,target=/workspace/.git/hooks,type=bind,readonly"
file: `.claude/settings.json`
> "Read(.devcontainer/**)"

### 3. technique: Syncing sandboxed session logs back to the host copies only *.jsonl transcripts under a namespaced key, prompts first, and skips symlinks, because copying everything would let the container plant memory files the host agent loads into its context
file: `install.sh`
> # Session logs only. Copying every file would let the container plant
>     # arbitrary content in ~/.claude/projects/<key>/, including memory/*.md,
>     # which host Claude Code loads into its context.
file: `install.sh`
> log_warn "This copies files from devcontainers to your host filesystem."
>     log_warn "Only proceed if you trust the container contents."
file: `README.md`
> > **Security note:** this copies container-authored data onto your host, so it prompts first (`--trusted` skips it). Only `*.jsonl` logs are copied, always under a `-devcontainer-<project>` key, so a container cannot plant files elsewhere in `~/.claude/projects/`. The transcripts are still container-authored text that a later host session will read.

### 4. idea: Agent-authored files that a later host agent session reads are a cross-boundary injection channel; memory and transcript files must be treated as untrusted when they come from a sandbox
file: `README.md`
> The transcripts are still container-authored text that a later host session will read.
file: `README.md`
> - **Deferred escape.** Container-planted code can get executed on the host, when the user performs some action on the host. Planting files under shared `.git` folder is an example escape path.

### 5. instance: The threat model names what container sandboxing of a bypass-mode agent does not stop: container escape, deferred escape, editor RPC to the host, the agent rewriting its own network rules (it has NET_ADMIN and sudo), and exfiltration of in-container tokens (unmeasured)
file: `README.md`
> - **Network rules overwrite.** Container has `NET_ADMIN` and passwordless sudo, its user can change the iptables rules dynamically.
> - **Exfiltration of in-container credentials.** Claude, GitHub, and other tokens provided to container are simply accessible inside it.
file: `devcontainer.json`
> "--cap-add=NET_ADMIN",

### 6. instance: Egress allowlisting for the agent (model API, GitHub, package registries via ipset + iptables) is documented as a manual in-container step, with stated gaps: DNS stays open as an exfiltration channel, per-IP CDN sharing, IPv6 unfiltered, rules lost on restart (unmeasured)
file: `README.md`
> - DNS is permitted (DNS remains an exfiltration channel)
> - The allowlist is per-IP, so any other site behind the same CDN address is also reachable
file: `README.md`
> - Rules are lost on container restart; re-apply them per session
