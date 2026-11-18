---
name: Route all agent traffic through an allowlist proxy outside the sandbox
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
The sandbox's only network path is a unix socket to a proxy outside it, which enforces a domain allowlist and refuses names that resolve to private addresses; the limit applies to every child process.

## Sources
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: sandbox-runtime's host-side HTTP and SOCKS proxies; interactive mode asks the user about new domains; read, not run
- sources/repos/anthropics__sandbox-runtime.md: resolved-address-guard.ts resolves an allowed name once, drops loopback, link-local and denied addresses, and dials the surviving address, since whoever controls a permitted name's DNS decides where it points
- sources/repos/code-philia__Req2Test-Bench.md: the sandbox has only loopback; a CONNECT proxy on a unix socket outside tunnels to allowlisted host:port and never terminates TLS; no private-address check stated

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
- 2026-11-16 b20: Sources line from antfu/dev-container
- 2026-11-16 f-b20: antfu/dev-container Sources line removed (verifier b20, log 2448: open egress by default, no private-address refusal and no unix-socket path, so it does not support this statement); now a counted line on fixed-boundary-over-approvals
- 2026-11-16 b54: gained a Sources line from Docker's microVM sandboxes post
- 2026-11-16 f-b54: Docker Sources line removed (verifier b54, log 8136): TCP forwarded to a host proxy with broad wildcard defaults and no stated private-address refusal or unix-socket path; moved to lethal-trifecta as an Implementations line
- 2026-11-17 b114: Sources line from the sandbox-runtime repo study
- 2026-11-17 b119: Sources line from the Req2Test-Bench repo; statement unchanged
