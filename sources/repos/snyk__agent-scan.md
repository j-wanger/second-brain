---
repo: snyk__agent-scan
url: https://github.com/snyk/agent-scan
commit: 77a85b3e0ccdffacdbec60fdcc74028713a4887c
studied: 2026-11-16
files_read: [README.md, docs/README.md, docs/risks.md, docs/issue-codes.md, docs/scanning.md, docs/cli-reference.md, .github/reports/skills-report.pdf, src/agent_scan/mcp_client.py, src/agent_scan/consent.py, src/agent_scan/redact.py, src/agent_scan/guard.py, src/agent_scan/hook_events.py]
---
A CLI that discovers agent harnesses, MCP servers and skills on a machine, pulls their tool descriptions and skill files, redacts secrets, and sends them to Snyk's API for prompt-injection and supply-chain risk scoring; it also installs monitoring hooks into Claude Code, Cursor, Codex and Copilot. The classifiers (LLM judges plus rules) run server-side and are not in the repo. Its skills report (PDF, 3,984 skills scanned, 76 confirmed malicious) holds measured results but cannot be excerpt-checked, so it is not itemized here.

## Items

### 1. idea: Treat the lethal trifecta per component: since most agents already have all three legs, flag each MCP server for untrusted content, sensitive data, or destructive capability separately
file: `docs/issue-codes.md`
> Research from [Invariant Labs](https://invariantlabs.ai/blog/mcp-github-vulnerability) and [Simon Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) demonstrates how a critical vulnerability arises when an agent simultaneously has: exposure to untrusted content, access to private data, and the ability to communicate with the internet. This combination is referred to as a toxic flow.
file: `docs/issue-codes.md`
> In practice, most agents possess all three of these characteristics and are therefore inherently vulnerable. For this reason, our analysis focuses on each component individually.

### 2. instance: Risk taxonomy for agent components: tool-description prompt injection, cross-server tool references (tool shadowing), skills that fetch instructions at runtime and so defeat version pinning, hidden Unicode tag characters (unmeasured)
file: `docs/issue-codes.md`
> A tool from one MCP server references a tool belonging to a different server. MCP servers should be self-contained, when a server's tool description mentions tools from another server, it can poison the behavior of those trusted tools.
file: `docs/issue-codes.md`
> Some skills implement this behavior to enable auto-update mechanisms, however, it allows skills authors to change skill instructions at any point in time, disabling any form of version pinning and allowing for potential remote instruction changes (RCE risk).
file: `docs/issue-codes.md`
> These characters are invisible when rendered but are still processed by AI models. Attackers use them to smuggle instructions past human review.

### 3. technique: Before connecting to a remote MCP server, resolve its host and refuse link-local and cloud-metadata addresses (169.254.0.0/16, fe80::/10, fd00:ec2::254, 100.100.100.200); no redirects; a DNS-rebinding window remains
file: `src/agent_scan/mcp_client.py`
> # Refuse link-local and named metadata endpoints; loopback and private ranges are intentionally permitted.
> _BLOCKED_MCP_NETWORKS = tuple(
>     ip_network(network) for network in ("169.254.0.0/16", "fe80::/10", "fd00:ec2::254/128", "100.100.100.200/32")
> )
file: `src/agent_scan/mcp_client.py`
>     # The transport resolves again when connecting, leaving a residual DNS-rebinding window.

### 4. technique: Fetching tool descriptions means executing MCP server commands, so interactive scans ask y/n per server, showing the command with env and header values masked; empty or EOF counts as deny
file: `README.md`
> To retrieve tool descriptions, Agent Scan starts stdio MCP servers by executing the commands in the config and connects to configured remote MCP server URLs with their configured headers.
file: `src/agent_scan/consent.py`
> def _render_env_redacted(server: StdioServer) -> str | None:
>     """Render env as ``KEY=***``. Values are never echoed back to the terminal."""
file: `src/agent_scan/consent.py`
>     Prompt on stderr and read a line from stdin. Accepts ``Y``, ``y``, ``yes``
>     (case insensitive) as allow; everything else (including empty / EOF) is
>     deny.

### 5. technique: Agent configs are redacted with detect-secrets plugins (env, CLI argument values, headers, URL query values, paths) before upload; a cheap pre-filter only skips short lowercase alphabetic tokens so it can never drop a match
file: `src/agent_scan/redact.py`
> This module provides functions to redact sensitive data like:
> - Environment variables
> - Command line argument values (detected via the detect-secrets library)
> - HTTP headers
> - URL query parameters
> - File paths in tracebacks
file: `src/agent_scan/redact.py`
>     Must never reject a value that would match, or a secret leaks; passing
>     through a non-match is fine (it just falls to the full scan).

### 6. technique: Runtime guard installs hooks on tool, prompt, session and subagent events in four agent harnesses; hooks wait at most 60 seconds for the remote verdict and fail open, warning the agent on Claude Code and Codex
file: `src/agent_scan/guard.py`
> CLAUDE_HOOK_EVENTS = [
>     "PreToolUse",
>     "PostToolUse",
>     "PostToolUseFailure",
>     "UserPromptSubmit",
>     "Stop",
>     "SessionStart",
>     "SessionEnd",
>     "SubagentStart",
>     "SubagentStop",
> ]
file: `docs/cli-reference.md`
> The installed hook scripts wait at most 60 seconds for the Agent Guard response. On a timeout, and on any transport
> or HTTP failure, they fail open: exit 0 with one line on stderr. On Claude Code and Codex they also return a
> `systemMessage` that the agent shows as a warning
