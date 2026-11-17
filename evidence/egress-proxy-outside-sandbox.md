---
name: Route all agent traffic through an allowlist proxy outside the sandbox
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
The sandbox's only network path is a unix socket to a proxy outside it, which enforces a domain allowlist and refuses names that resolve to private addresses; the limit applies to every child process.

## Sources
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: sandbox-runtime's host-side HTTP and SOCKS proxies; interactive mode asks the user about new domains; read, not run

- notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md: all outbound TCP goes through a host-side proxy, deny by default with a domain allowlist and a policy log; UDP and ICMP blocked; the default allowlist holds broad wildcards

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
- 2026-11-16 b20: Sources line from antfu/dev-container
- 2026-11-16 f-b20: antfu/dev-container Sources line removed (verifier b20, log 2448: open egress by default, no private-address refusal and no unix-socket path, so it does not support this statement); now a counted line on fixed-boundary-over-approvals
- 2026-11-16 b54: gained a Sources line from Docker's microVM sandboxes post
