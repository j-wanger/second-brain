---
name: Route all agent traffic through an allowlist proxy outside the sandbox
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
The sandbox's only network path is a unix socket to a proxy outside it, which enforces a domain allowlist and refuses names that resolve to private addresses; the limit applies to every child process.

## Sources
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: sandbox-runtime's host-side HTTP and SOCKS proxies; interactive mode asks the user about new domains; read, not run
- notes/items/gh-antfu-dev-container.md: agent services join only an internal Docker network; the broker joins both with IP forwarding off and is reached through proxy environment variables and its public CA

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
- 2026-11-16 b20: Sources line from antfu/dev-container
